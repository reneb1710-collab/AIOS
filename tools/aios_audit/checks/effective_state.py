"""Category 6 — protected / effective-state contradictions.

Structural consistency only: this check never judges legal validity.  It
looks for documents whose own lifecycle state is non-effective while their
prose claims authority, effectiveness, release, or acceptance without an
obvious review record.
"""

from __future__ import annotations

import re
from typing import List

from ..model import Confidence, Severity
from .base import finding, register
from .identifiers import _filename_identifier
from .register import GOVERNED_PREFIXES

CLAIM_PATTERNS = [
    ("claims effectiveness", re.compile(r"\bis\s+effective\b", re.IGNORECASE)),
    ("claims binding authority", re.compile(r"\bis\s+binding\b", re.IGNORECASE)),
    ("claims authoritative status", re.compile(r"\bis\s+(?:the\s+)?authoritative\b", re.IGNORECASE)),
    ("claims normative status", re.compile(r"\bis\s+normative\b", re.IGNORECASE)),
    ("claims ratification", re.compile(r"\b(?:is|has\s+been)\s+ratified\b", re.IGNORECASE)),
    ("claims release", re.compile(r"\bis\s+(?:hereby\s+)?released\b", re.IGNORECASE)),
    ("claims adoption", re.compile(r"\bis\s+hereby\s+(?:adopted|established|constituted)\b", re.IGNORECASE)),
]

# Authority claims only count when they are declarative self-references
# ("This document is binding"), not interrogative or indirect phrasing.
SELF_REFERENCE_RE = re.compile(r"\bthis\b[^.\n]{0,80}$", re.IGNORECASE)

NEGATION_RE = re.compile(
    r"(?:\bnot\b|\bnon[- ]?\b|\bnever\b|\bcannot\b|\bdoes\s+not\b|\bisn'?t\b|\bno\s+)\s*$",
    re.IGNORECASE,
)

ACCEPTANCE_RE = re.compile(
    r"\b(?:independent|formal|constitutional|independent architecture)\s+"
    r"(?:review|assessment)\b[^.\n]{0,120}?"
    r"\b(?:found no|accepted|approved|passed|closed|endorsed|confirmed)\b",
    re.IGNORECASE,
)

DRAFT_STATES = {"DRAFT", "PROVISIONAL"}


def _own_status_state(doc) -> str:
    """Normalized own-status of a document from its metadata block."""
    from .gov_status import extract_status_fields, normalize_state

    labels = {"document status", "lifecycle state", "architecture status", "review status"}
    for field_ in extract_status_fields(doc):
        if field_.label.lower() in labels:
            state = normalize_state(field_.value)
            if state != "UNKNOWN":
                return state
    return "UNKNOWN"


def _negated(line: str, start: int) -> bool:
    window = line[max(0, start - 40) : start]
    return bool(NEGATION_RE.search(window))


@register("effective-state", "EFFECTIVE")
def check_effective_state(ctx) -> list:
    findings: List[dict] = []
    for doc in ctx.docs:
        own = _own_status_state(doc)
        in_fence = False
        for line_no, line in enumerate(doc.lines, start=1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for label, rx in CLAIM_PATTERNS:
                m = rx.search(line)
                if not m:
                    continue
                prefix = line[max(0, m.start() - 90) : m.start()]
                if not SELF_REFERENCE_RE.search(prefix):
                    continue  # not a declarative self-claim
                if _negated(line, m.start()):
                    continue
                # A negation later in the same clause also defuses the claim.
                tail = line[m.end() : m.end() + 40].lower()
                if tail.lstrip().startswith(("not", "non-", "never")):
                    continue
                if own in DRAFT_STATES:
                    findings.append(
                        finding(
                            "EFF-DRAFT-AUTH",
                            "EFFECTIVE",
                            Severity.MEDIUM,
                            Confidence.MEDIUM,
                            f"Draft/provisional document {label}: {m.group(0)!r}.",
                            file=doc.rel_path,
                            line=line_no,
                            evidence=[line.strip()[:200]],
                            suggestion="Confirm that the wording does not imply authority beyond the document's draft state.",
                        )
                    )
                else:
                    findings.append(
                        finding(
                            "EFF-CLAIM",
                            "EFFECTIVE",
                            Severity.INFO,
                            Confidence.LOW,
                            f"{label.capitalize()} observed: {m.group(0)!r} (document state: {own}).",
                            file=doc.rel_path,
                            line=line_no,
                            evidence=[line.strip()[:200]],
                        )
                    )
                break

        # Acceptance claimed without an obvious review record reference.
        from ..docs import find_links

        text = "\n".join(doc.lines)
        references_review_file = any(
            token in text for token in ("docs/reviews/", "REV-")
        ) or any("/reviews/" in link.target for link in find_links(doc))
        if not references_review_file:
            for m in ACCEPTANCE_RE.finditer(text):
                line_no = text.count("\n", 0, m.start()) + 1
                findings.append(
                    finding(
                        "EFF-NO-REVIEW",
                        "EFFECTIVE",
                        Severity.LOW,
                        Confidence.MEDIUM,
                        "Acceptance language cites a review outcome but the document references no existing review record.",
                        file=doc.rel_path,
                        line=line_no,
                        evidence=[doc.lines[line_no - 1].strip()[:200]],
                        suggestion="Link the review record or record where the acceptance decision lives.",
                    )
                )
                break  # one finding per document is enough

        # Unregistered governed asset referenced as effective.
        fid = _filename_identifier(doc.rel_path)
        if (
            fid
            and doc.rel_path.startswith(GOVERNED_PREFIXES)
            and own == "EFFECTIVE"
        ):
            register_doc = ctx.doc_by_path(ctx.config.get("register_document", "docs/register/current-inventory.md"))
            if register_doc is not None and fid not in register_doc.text:
                findings.append(
                    finding(
                        "EFF-UNREG",
                        "EFFECTIVE",
                        Severity.MEDIUM,
                        Confidence.MEDIUM,
                        f"Effective asset {fid} is not present in the register/inventory view.",
                        file=doc.rel_path,
                    )
                )
    return findings


__all__ = ["check_effective_state"]
