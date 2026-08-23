"""Category 8 — baseline / tag consistency (read-only)."""

from __future__ import annotations

import re
from typing import Dict, List, Set, Tuple

from .. import gitutil
from ..model import Confidence, Severity
from .base import finding, register

COMMIT_RE = re.compile(r"(?<![\w])([0-9a-f]{7,40})(?![\w])")
TAG_NAME_RE = re.compile(r"(?<![\w])((?:baseline|release)/[\w.-]+|v\d+\.\d+\.\d+)(?![\w])")
TAG_HASH_PAIR_RE = re.compile(
    r"(?<![\w])((?:baseline|release)/[\w.-]+|v\d+\.\d+\.\d+)\s*(?:=|@|->|\u2192|points?\s+(?:at|to)|commit)\s*"
    r"([0-9a-f]{7,40})",
    re.IGNORECASE,
)
MANIFEST_PATH_RE = re.compile(r"`([^`\n]+\.md)`")


@register("baseline-tags", "BASELINE")
def check_baseline_tags(ctx) -> list:
    findings: List[dict] = []
    git = ctx.git
    git_usable = bool(git and git.available and git.is_repo)

    referenced_tags: Set[str] = set()
    referenced_commits: Dict[str, Tuple[str, int]] = {}
    tag_hash_claims: List[Tuple[str, str, str, int]] = []

    for doc in ctx.docs:
        in_fence = False
        for line_no, line in enumerate(doc.lines, start=1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for m in TAG_NAME_RE.finditer(line):
                tag = m.group(1)
                if tag.startswith("v") and "baseline" not in tag:
                    # bare semantic versions are usually release names; only
                    # treat them as tags when paired with a commit or 'tag'
                    if not re.search(r"\btag\b", line, re.IGNORECASE):
                        continue
                # Slash-form names ("release/ratification") are only treated as
                # Git tags when backticked or when the line discusses tags;
                # otherwise prose like "the release/ratification boundary"
                # would be misread.
                before = line[max(0, m.start() - 2) : m.start()]
                after = line[m.end() : m.end() + 2]
                if f"`{tag}`" in line or re.search(r"\btag\b", line, re.IGNORECASE):
                    referenced_tags.add(tag)
                elif before.endswith("`") and after.startswith("`"):
                    referenced_tags.add(tag)
            for m in TAG_HASH_PAIR_RE.finditer(line):
                tag_hash_claims.append((m.group(1), m.group(2), doc.rel_path, line_no))
            for m in COMMIT_RE.finditer(line):
                sha = m.group(1)
                if sha not in referenced_commits:
                    referenced_commits[sha] = (doc.rel_path, line_no)

    # Commit references must resolve when git is available.
    git_note_emitted = False
    for sha, (file_, line_no) in sorted(referenced_commits.items()):
        exists = gitutil.commit_exists(ctx.root, sha) if git_usable else None
        if exists is False:
            findings.append(
                finding(
                    "BASE-COMMIT-MISSING",
                    "BASELINE",
                    Severity.HIGH,
                    Confidence.HIGH,
                    f"Documented source-baseline commit {sha} does not exist in this repository.",
                    file=file_,
                    line=line_no,
                    evidence=[f"{file_}:{line_no} references commit {sha}"],
                    suggestion="Confirm whether history was rewritten after the reference was written.",
                )
            )
        elif exists is None and not git_note_emitted:
            git_note_emitted = True
            findings.append(
                finding(
                    "BASE-GIT-SKIP",
                    "BASELINE",
                    Severity.INFO,
                    Confidence.HIGH,
                    "Git unavailable; baseline commits/tags could not be verified against history.",
                )
            )

    # Tag existence and target consistency.
    actual_tags: Dict[str, str] = dict(git.tags) if git_usable else {}
    for tag in sorted(referenced_tags):
        if git_usable and tag not in actual_tags and gitutil.resolve_tag(ctx.root, tag) is None:
            findings.append(
                finding(
                    "BASE-TAG-MISSING",
                    "BASELINE",
                    Severity.MEDIUM,
                    Confidence.MEDIUM,
                    f"Documents reference baseline tag {tag!r} but no such tag exists.",
                    suggestion="Tags must not be modified by the auditor; reconcile the documented baseline.",
                )
            )
    for claim_tag, claim_sha, file_, line_no in tag_hash_claims:
        if not git_usable:
            break
        resolved = gitutil.resolve_tag(ctx.root, claim_tag)
        if resolved is None:
            continue  # missing-tag case already reported
        if not resolved.startswith(claim_sha):
            findings.append(
                finding(
                    "BASE-TAG-TARGET",
                    "BASELINE",
                    Severity.HIGH,
                    Confidence.HIGH,
                    f"Tag {claim_tag!r} points at {resolved[:12]}, but documents claim it points at {claim_sha[:12]}.",
                    file=file_,
                    line=line_no,
                    evidence=[f"{file_}:{line_no}: {claim_tag} -> {claim_sha[:12]}"],
                )
            )

    # Unexpected tags: exist locally but never referenced by any document.
    for tag in sorted(actual_tags):
        if tag not in referenced_tags and not any(tag.startswith(t + "/") for t in referenced_tags):
            findings.append(
                finding(
                    "BASE-TAG-UNEXPECTED",
                    "BASELINE",
                    Severity.INFO,
                    Confidence.MEDIUM,
                    f"Tag {tag!r} exists but is not referenced by any document.",
                    evidence=[f"tag commit: {actual_tags[tag][:12]}"],
                )
            )

    # Expected baseline tag from configuration or inferred from releases/.
    expected: List[str] = list(ctx.config.get("expected_tags", []))
    if not expected:
        for path in ctx.all_files:
            m = re.match(r"^releases/(v\d+\.\d+\.\d+)-", path)
            if m:
                expected.append(m.group(1))
    for tag in sorted(set(expected)):
        if git_usable and tag not in actual_tags:
            findings.append(
                finding(
                    "BASE-EXPECTED-TAG",
                    "BASELINE",
                    Severity.LOW,
                    Confidence.MEDIUM,
                    f"Release records describe baseline {tag!r}, but the expected tag does not exist.",
                    evidence=["inferred from releases/ directory naming"],
                    suggestion="Expected only once a release decision has been made.",
                )
            )

    # Release manifest membership: listed files must exist.
    for path in ctx.all_files:
        if path.endswith("release-manifest.md"):
            manifest_doc = ctx.doc_by_path(path)
            if manifest_doc is None:
                continue
            base_dir = path.rsplit("/", 1)[0] if "/" in path else "."
            in_fence = False
            for line_no, line in enumerate(manifest_doc.lines, start=1):
                stripped = line.strip()
                if stripped.startswith("```") or stripped.startswith("~~~"):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                for m in MANIFEST_PATH_RE.finditer(line):
                    token = m.group(1).strip()
                    if token.startswith(("http", "#")) or ".." in token.split("/"):
                        continue
                    target = f"{base_dir}/{token}" if base_dir != "." else token
                    if not (ctx.root / target.replace("\\", "/")).exists() and not (
                        ctx.root / token.replace("\\", "/")
                    ).exists():
                        findings.append(
                            finding(
                                "BASE-MANIFEST",
                                "BASELINE",
                                Severity.HIGH,
                                Confidence.HIGH,
                                f"Release manifest lists {token!r} but the file does not exist.",
                                file=path,
                                line=line_no,
                                evidence=[line.strip()[:200]],
                            )
                        )
    return findings


__all__ = ["check_baseline_tags"]
