"""Category 5 — governance status consistency across documents.

The checker extracts lifecycle claims (**Label:** value metadata plus WP
section statuses), normalizes them into comparable states, and reports
contradictions between different documents about the same subject, with
evidence from both sides.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List, Optional

from ..docs import StatusField, extract_status_fields
from ..model import Confidence, Severity
from .base import finding, register
from .identifiers import _filename_identifier

# Labels whose value expresses a lifecycle/status claim.
STATUS_LABELS = {
    "document status",
    "document state",
    "lifecycle state",
    "current status",
    "programme status",
    "status",
    "decision",
    "review status",
    "architecture status",
    "artifact type",
    "inventory status",
    "release decision",
    "state",
}

WP_SECTION_RE = re.compile(r"WP-\d{3}")
VERSION_RE = re.compile(r"v\d+\.\d+\.\d+")


@dataclass
class Claim:
    subject: str
    subject_kind: str  # "wp" | "identifier" | "release"
    state: str  # normalized state token
    raw: str
    file: str
    line: int


def normalize_state(value: str) -> str:
    v = value.lower()
    # Strip negated positive states ("non-effective", "not ratified", ...)
    # so they cannot be mistaken for affirmative claims.
    v = re.sub(
        r"\b(?:non[-\s]?|not\s+|never\s+)\s*"
        r"(effective|ratified|approved|accepted|released|adopted|complete[d]?|ready)\b",
        " ",
        v,
    )
    ordered_rules = [
        ("not ready", "NOT_READY"),
        ("not accepted", "NOT_READY"),
        ("ready", "READY"),
        ("not started", "NOT_STARTED"),
        ("review ready", "REVIEW_READY"),
        ("under review", "REVIEW"),
        ("for review", "REVIEW"),
        ("in review", "REVIEW"),
        ("review", "REVIEW"),
        ("released", "RELEASED"),
        ("effective", "EFFECTIVE"),
        ("ratified", "RATIFIED"),
        ("approved", "APPROVED"),
        ("accepted", "ACCEPTED"),
        ("adopted", "ADOPTED"),
        ("complete", "COMPLETE"),
        ("in progress", "IN_PROGRESS"),
        ("planned", "PLANNED"),
        ("deferred", "DEFERRED"),
        ("archived", "ARCHIVED"),
        ("withdrawn", "WITHDRAWN"),
        ("superseded", "SUPERSEDED"),
        ("registered", "REGISTERED"),
        ("draft", "DRAFT"),
        ("provisional", "PROVISIONAL"),
        ("future", "FUTURE"),
        ("pending", "PENDING"),
    ]
    for needle, token in ordered_rules:
        if needle in v:
            return token
    return "UNKNOWN"


ADVANCED_STATES = {"RELEASED", "EFFECTIVE", "RATIFIED", "COMPLETE"}
UNSTARTED_STATES = {"NOT_STARTED"}
INCOMPATIBLE_PAIRS = {
    frozenset({"NOT_STARTED", "RELEASED"}): Severity.HIGH,
    frozenset({"NOT_STARTED", "EFFECTIVE"}): Severity.HIGH,
    frozenset({"NOT_STARTED", "RATIFIED"}): Severity.HIGH,
    frozenset({"NOT_STARTED", "COMPLETE"}): Severity.HIGH,
    frozenset({"NOT_READY", "READY"}): Severity.HIGH,
    frozenset({"NOT_READY", "RELEASED"}): Severity.HIGH,
    frozenset({"NOT_READY", "EFFECTIVE"}): Severity.CRITICAL,
    frozenset({"DRAFT", "RELEASED"}): Severity.MEDIUM,
    frozenset({"DRAFT", "EFFECTIVE"}): Severity.MEDIUM,
}


def _subject_for_field(doc, field_: StatusField, wp_index) -> Optional[Claim]:
    state = normalize_state(field_.value)
    if state == "UNKNOWN":
        return None
    label = field_.label.lower()
    # WP section statuses: "**Current status:** ..." under a "### WP-00X ..." heading
    m = WP_SECTION_RE.search(field_.section or "")
    if m and label in {"current status", "status"}:
        return Claim(m.group(0), "wp", state, field_.value, doc.rel_path, field_.line)
    if label == "decision":
        version = VERSION_RE.search(doc.lines[0] if doc.lines else "") or VERSION_RE.search(
            "\n".join(doc.lines[:10])
        )
        subject = f"release {version.group(0)}" if version else f"decision in {doc.rel_path}"
        return Claim(subject, "release", state, field_.value, doc.rel_path, field_.line)
    if label in {"programme status"}:
        fid = _filename_identifier(doc.rel_path) or doc.rel_path
        return Claim(fid, "identifier", state, field_.value, doc.rel_path, field_.line)
    if label in {"document status", "lifecycle state", "architecture status", "review status", "document state"}:
        fid = _filename_identifier(doc.rel_path)
        if fid:
            return Claim(fid, "identifier", state, field_.value, doc.rel_path, field_.line)
        return Claim(doc.rel_path, "document", state, field_.value, doc.rel_path, field_.line)
    return None


def collect_claims(ctx) -> List[Claim]:
    claims: List[Claim] = []
    for doc in ctx.docs:
        # A document titled after a work package makes claims about that WP.
        h1_wp = None
        for heading in doc.headings:
            m = WP_SECTION_RE.search(heading.text)
            if m:
                h1_wp = m.group(0)
                break
        for field_ in extract_status_fields(doc):
            if field_.label.lower() not in STATUS_LABELS:
                continue
            claim = _subject_for_field(doc, field_, None)
            if claim:
                claims.append(claim)
                if (
                    h1_wp
                    and claim.subject != h1_wp
                    and claim.subject_kind in {"identifier", "document"}
                    and field_.label.lower()
                    in {"document status", "lifecycle state", "architecture status", "status"}
                ):
                    claims.append(
                        Claim(h1_wp, "wp", claim.state, claim.raw, claim.file, claim.line)
                    )
        # Inline WP status sentences, e.g. "WP-001 is currently **Approved**"
        in_fence = False
        for line_no, line in enumerate(doc.lines, start=1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for m in re.finditer(r"(WP-\d{3})\s+(?:is\s+)?(?:currently\s+)?\*\*([^*]+)\*\*", line):
                state = normalize_state(m.group(2))
                if state != "UNKNOWN":
                    claims.append(Claim(m.group(1), "wp", state, m.group(2), doc.rel_path, line_no))
    return claims


@register("gov-status", "GOV-STATUS")
def check_gov_status(ctx) -> list:
    findings: List[dict] = []
    claims = [c for c in collect_claims(ctx) if c.subject_kind in {"wp", "release", "identifier"}]

    by_subject: Dict[str, List[Claim]] = {}
    for claim in claims:
        by_subject.setdefault(claim.subject, []).append(claim)

    reported = set()
    for subject, subject_claims in sorted(by_subject.items()):
        for i in range(len(subject_claims)):
            for j in range(i + 1, len(subject_claims)):
                a, b = subject_claims[i], subject_claims[j]
                if a.file == b.file:
                    continue  # same-document nuance handled by EFFECTIVE checks
                key = frozenset({a.state, b.state})
                severity = INCOMPATIBLE_PAIRS.get(key)
                if severity is None:
                    continue
                dedup = (subject, key)
                if dedup in reported:
                    continue
                reported.add(dedup)
                first, second = sorted((a, b), key=lambda c: (c.file, c.line))
                findings.append(
                    finding(
                        "GOV-CONTRA",
                        "GOV-STATUS",
                        severity,
                        Confidence.MEDIUM,
                        (
                            f"Conflicting status claims for {subject}: "
                            f"{first.file} says {first.raw!r} ({first.state}); "
                            f"{second.file} says {second.raw!r} ({second.state})."
                        ),
                        file=first.file,
                        line=first.line,
                        evidence=[
                            f"{first.file}:{first.line} — **{subject}** = {first.raw}",
                            f"{second.file}:{second.line} — **{subject}** = {second.raw}",
                        ],
                        related_files=(second.file,),
                        suggestion="Reconcile the lifecycle status through the applicable governing record.",
                    )
                )
    return findings


__all__ = ["check_gov_status", "collect_claims", "normalize_state"]
