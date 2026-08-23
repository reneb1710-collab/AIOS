"""Category 3 — file/reference integrity."""

from __future__ import annotations

import re
from pathlib import Path, PurePosixPath
from typing import List

from ..docs import find_links
from ..model import Confidence, Severity
from .base import finding, register

EXTERNAL_SCHEMES = ("http://", "https://", "mailto:", "ftp://", "tel:", "#")
WINDOWS_ABS_RE = re.compile(r"^[A-Za-z]:[\\/]")
_POSIX_ABS_RE = re.compile(r"^/(?!/)")


def _case_sensitive_exists(root: Path, resolved: Path) -> bool:
    """On case-insensitive filesystems also detect case mismatches."""
    if not resolved.exists():
        return False
    try:
        rel = resolved.relative_to(root)
    except ValueError:
        return True
    current = root
    for part in rel.parts:
        names = [p.name for p in current.iterdir()] if current.is_dir() else []
        if part not in names:
            return False  # exact-case miss
        current = current / part
    return True


@register("references", "REFERENCE")
def check_references(ctx) -> list:
    findings: List[dict] = []
    seen_missing = set()
    for doc in ctx.docs:
        for link in find_links(doc):
            target = link.target
            if not target or any(target.startswith(s) for s in EXTERNAL_SCHEMES):
                continue
            if target.startswith("mailto:") or "@" in target and "/" not in target:
                continue
            evidence_line = doc.lines[link.line - 1].strip()[:200] if link.line <= len(doc.lines) else ""

            if WINDOWS_ABS_RE.match(target):
                findings.append(
                    finding(
                        "REF-WIN",
                        "REFERENCE",
                        Severity.MEDIUM,
                        Confidence.HIGH,
                        f"Absolute Windows path reference {target!r} cannot resolve inside the repository.",
                        file=doc.rel_path,
                        line=link.line,
                        evidence=[evidence_line],
                    )
                )
                continue
            if _POSIX_ABS_RE.match(target) and not target.startswith("//"):
                findings.append(
                    finding(
                        "REF-ABS",
                        "REFERENCE",
                        Severity.MEDIUM,
                        Confidence.HIGH,
                        f"Absolute POSIX path reference {target!r} does not point into the repository tree.",
                        file=doc.rel_path,
                        line=link.line,
                        evidence=[evidence_line],
                    )
                )
                continue
            if "\\" in target:
                findings.append(
                    finding(
                        "REF-BACKSLASH",
                        "REFERENCE",
                        Severity.LOW,
                        Confidence.HIGH,
                        f"Backslash (Windows-style) separator in relative reference {target!r}.",
                        file=doc.rel_path,
                        line=link.line,
                        evidence=[evidence_line],
                        suggestion="Use forward slashes so links work on all platforms.",
                    )
                )

            normalized = target.replace("\\", "/")
            base_dir = PurePosixPath(doc.rel_path).parent
            resolved = PurePosixPath(base_dir, normalized)
            parts: List[str] = []
            for part in resolved.parts:
                if part == ".":
                    continue
                if part == "..":
                    if parts:
                        parts.pop()
                    else:
                        break
                else:
                    parts.append(part)
            else:
                repo_rel = "/".join(parts)
                fs_path = ctx.root.joinpath(*parts)
                # Only links containing '..' (or symlinked components) can
                # escape the repository root; resolve() is a syscall-heavy
                # Windows operation, so run it solely for candidate escapes.
                outside = False
                if ".." in resolved.parts:
                    try:
                        fs_path.resolve().relative_to(ctx.root)
                    except ValueError:
                        outside = True
                if outside:
                    findings.append(
                        finding(
                            "REF-OUT",
                            "REFERENCE",
                            Severity.HIGH,
                            Confidence.HIGH,
                            f"Reference {target!r} escapes the repository boundary.",
                            file=doc.rel_path,
                            line=link.line,
                            evidence=[evidence_line],
                        )
                    )
                    continue
                if not fs_path.exists():
                    key = (doc.rel_path, repo_rel)
                    if key not in seen_missing:
                        seen_missing.add(key)
                    findings.append(
                        finding(
                            "REF-MISS",
                            "REFERENCE",
                            Severity.HIGH,
                            Confidence.HIGH,
                            f"Reference target does not exist: {repo_rel}",
                            file=doc.rel_path,
                            line=link.line,
                            evidence=[evidence_line or f"-> {repo_rel}"],
                            suggestion="Fix the link or restore the referenced file.",
                        )
                    )
                    continue
                if not _case_sensitive_exists(ctx.root, fs_path):
                    findings.append(
                        finding(
                            "REF-CASE",
                            "REFERENCE",
                            Severity.LOW,
                            Confidence.HIGH,
                            f"Reference {repo_rel} exists but with different letter case.",
                            file=doc.rel_path,
                            line=link.line,
                            evidence=[evidence_line],
                            suggestion="Match the exact on-disk casing to keep links portable.",
                        )
                    )
                continue
            # loop broke early: too many '..'
            findings.append(
                finding(
                    "REF-OUT",
                    "REFERENCE",
                    Severity.HIGH,
                    Confidence.HIGH,
                    f"Reference {target!r} escapes the repository boundary.",
                    file=doc.rel_path,
                    line=link.line,
                    evidence=[evidence_line],
                )
            )
    return findings


__all__ = ["check_references"]
