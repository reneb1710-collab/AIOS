"""Category 7 — review traceability."""

from __future__ import annotations

import re
from typing import List

from ..model import Confidence, Severity
from .base import finding, register
from .identifiers import build_identifier_index

DATE_RE = re.compile(r"\b(20\d{2})-(\d{2})-(\d{2})\b")
REVIEWER_LABELS = ("reviewer", "reviewers", "review authority", "reviewed by", "reviewing role", "review team")


@register("reviews", "REVIEW")
def check_reviews(ctx) -> list:
    findings: List[dict] = []

    # 1. Review record completeness (navigation views are not records).
    for doc in ctx.docs:
        if not doc.rel_path.startswith("docs/reviews/"):
            continue
        if doc.rel_path.endswith("README.md"):
            continue
        text_lower = "\n".join(doc.lines).lower()
        has_reviewer = any(label in text_lower for label in REVIEWER_LABELS)
        if not has_reviewer:
            findings.append(
                finding(
                    "REV-NO-REVIEWER",
                    "REVIEW",
                    Severity.MEDIUM,
                    Confidence.MEDIUM,
                    "Review record contains no reviewer identity.",
                    file=doc.rel_path,
                    evidence=["No 'Reviewer(s)', 'Review authority', or equivalent field was found."],
                )
            )
        if not DATE_RE.search("\n".join(doc.lines)):
            findings.append(
                finding(
                    "REV-NO-DATE",
                    "REVIEW",
                    Severity.MEDIUM,
                    Confidence.MEDIUM,
                    "Review record contains no review date (expected ISO YYYY-MM-DD).",
                    file=doc.rel_path,
                )
            )

    # 2. References to reviews whose record does not exist.
    index = getattr(ctx, "_identifier_index", None)
    if index is None:
        index = build_identifier_index(ctx)
        ctx._identifier_index = index
    for ident, occs in sorted(index.occurrences.items()):
        if index.defined_anywhere(ident):
            continue
        if not (re.fullmatch(r"AIOS-(?:ARCH|REV)-\d+", ident) or re.fullmatch(r"REV-\d{3}", ident)):
            continue
        ref_files = sorted({o.file for o in occs})
        findings.append(
            finding(
                "REV-MISSING",
                "REVIEW",
                Severity.HIGH,
                Confidence.MEDIUM,
                f"Reference to review {ident} but no review record for it exists under docs/reviews/.",
                file=ref_files[0],
                line=next(o.line for o in occs if o.file == ref_files[0]),
                evidence=tuple(f"{o.file}:{o.line}" for o in occs[:6]),
                suggestion="Historical reviews are not reconstructed; confirm the identifier is correct.",
            )
        )
    return findings


__all__ = ["check_reviews"]
