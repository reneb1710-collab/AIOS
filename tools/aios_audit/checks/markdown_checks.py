"""Category 9 — Markdown / document structure."""

from __future__ import annotations

import re
from collections import Counter
from typing import List

from ..docs import find_links, github_anchor, suspicious_mojibake_spans
from ..model import Confidence, Severity
from .base import finding, register

_NUMBERED_HEADING_RE = re.compile(r"^\d+(\.\d+)*[.)]?\s")


@register("markdown-structure", "MARKDOWN")
def check_markdown(ctx) -> list:
    findings: List[dict] = []

    for doc in ctx.docs:
        # Encoding corruption / mojibake
        if doc.decode_error:
            findings.append(
                finding(
                    "MD-ENCODING",
                    "MARKDOWN",
                    Severity.MEDIUM,
                    Confidence.HIGH,
                    "File is not valid UTF-8; content was decoded with a fallback codec.",
                    file=doc.rel_path,
                )
            )
        in_fence = False
        for line_no, line in enumerate(doc.lines, start=1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for start, end in suspicious_mojibake_spans(line):
                findings.append(
                    finding(
                        "MD-MOJIBAKE",
                        "MARKDOWN",
                        Severity.MEDIUM,
                        Confidence.MEDIUM,
                        f"Suspicious encoding artifact {line[start:end]!r} (possible UTF-8/Latin-1 corruption).",
                        file=doc.rel_path,
                        line=line_no,
                        evidence=[line.strip()[:200]],
                    )
                )
                break

            # Malformed links: occurrences of "](" not consumed by a well-formed link.
            wellformed_spans = [(m.start(), m.end()) for m in re.finditer(
                r"!?\[[^\]]*\]\([^)\s]+(?:\s+\"[^\"]*\")?\)", line
            )]
            covered = [
                pos for s, e in wellformed_spans for pos in range(s, e)
            ]
            for m in re.finditer(r"\]\(", line):
                if m.start() not in covered:
                    findings.append(
                        finding(
                            "MD-BROKEN-LINK",
                            "MARKDOWN",
                            Severity.LOW,
                            Confidence.MEDIUM,
                            "Malformed Markdown link syntax (unmatched '](').",
                            file=doc.rel_path,
                            line=line_no,
                            evidence=[line.strip()[:200]],
                        )
                    )
                    break

        # Duplicate headings (suspicious only when non-numbered and repeated)
        heading_counts = Counter()
        for h in doc.headings:
            if _NUMBERED_HEADING_RE.match(h.text):
                continue
            key = (h.level, h.text.lower())
            heading_counts[key] += 1
        reported_dupes = set()
        for h in doc.headings:
            key = (h.level, h.text.lower())
            if heading_counts[key] > 1 and key not in reported_dupes:
                reported_dupes.add(key)
                findings.append(
                    finding(
                        "MD-DUP-HEADING",
                        "MARKDOWN",
                        Severity.INFO,
                        Confidence.LOW,
                        f"Duplicate level-{h.level} heading {h.text!r} appears {heading_counts[key]} times.",
                        file=doc.rel_path,
                        line=h.line,
                    )
                )

        # Link anchor validation (intra-document and cross-document).
        anchors_by_file = {d.rel_path: {h.anchor for h in d.headings} for d in ctx.docs}
        for link in find_links(doc):
            if link.anchor is None:
                continue
            if link.target == "":
                anchors = anchors_by_file.get(doc.rel_path, set())
                target_desc = doc.rel_path
            else:
                normalized_target = link.target.replace("\\", "/")
                base_dir = doc.rel_path.rsplit("/", 1)[0] if "/" in doc.rel_path else "."
                from pathlib import PurePosixPath

                resolved = str(PurePosixPath(base_dir, normalized_target))
                resolved = resolved.replace("./", "", 1) if resolved.startswith("./") else resolved
                anchors = anchors_by_file.get(resolved)
                if anchors is None:
                    continue  # missing-file case is REFERENCE's job
                target_desc = resolved
            expected = github_anchor(link.anchor)
            if link.anchor not in anchors and expected not in anchors:
                findings.append(
                    finding(
                        "MD-ANCHOR",
                        "MARKDOWN",
                        Severity.LOW,
                        Confidence.MEDIUM,
                        f"Link references nonexistent section #{link.anchor!r} in {target_desc}.",
                        file=doc.rel_path,
                        line=link.line,
                        evidence=[f"anchor not found in headings of {target_desc}"],
                    )
                )
    return findings


__all__ = ["check_markdown"]
