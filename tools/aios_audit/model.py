"""Core finding model for the AIOS repository integrity auditor.

The auditor is strictly read-only: every check produces Finding records and
nothing else.  Finding IDs are deterministic (rule + content hash) so that
JSON output is stable across runs.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from enum import IntEnum
from typing import Optional, Sequence


class Severity(IntEnum):
    """Finding severity, ordered so that filtering "at or above" works."""

    INFO = 0
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4

    @classmethod
    def parse(cls, value: str) -> "Severity":
        try:
            return cls[value.strip().upper()]
        except KeyError:
            valid = ", ".join(s.name for s in cls)
            raise ValueError(f"unknown severity {value!r}; expected one of: {valid}") from None


class Confidence(IntEnum):
    """How confident the checker is that a finding is a real defect."""

    LOW = 0
    MEDIUM = 1
    HIGH = 2

    @classmethod
    def parse(cls, value: str) -> "Confidence":
        try:
            return cls[value.strip().upper()]
        except KeyError:
            valid = ", ".join(c.name for c in cls)
            raise ValueError(f"unknown confidence {value!r}; expected one of: {valid}") from None


# Audit categories. Each check module registers itself under exactly one.
# TOOLING covers auditor-configuration health rather than repository state.
CATEGORIES = (
    "GIT",
    "IDENTIFIER",
    "REFERENCE",
    "REGISTER",
    "GOV-STATUS",
    "EFFECTIVE",
    "REVIEW",
    "BASELINE",
    "MARKDOWN",
    "ORPHAN",
    "TOOLING",
)

# Pseudo-category reserved for baseline-mechanism errors (fail-closed).
BASELINE_ERROR_CATEGORY = "BASELINE"


@dataclass(frozen=True)
class Finding:
    rule: str
    category: str
    severity: Severity
    confidence: Confidence
    description: str
    file: Optional[str] = None
    line: Optional[int] = None
    evidence: tuple = ()
    related_files: tuple = ()
    suggestion: str = ""

    @property
    def id(self) -> str:
        payload = "\x1f".join(
            (
                self.rule,
                self.category,
                self.file or "",
                str(self.line or ""),
                self.description,
                "\x1e".join(self.evidence),
            )
        )
        digest = hashlib.sha1(payload.encode("utf-8", "replace")).hexdigest()
        return f"{self.rule}-{digest[:10]}"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "rule": self.rule,
            "category": self.category,
            "severity": self.severity.name,
            "confidence": self.confidence.name,
            "file": self.file,
            "line": self.line,
            "description": self.description,
            "evidence": list(self.evidence),
            "related_files": list(self.related_files),
            "suggestion": self.suggestion,
        }


def sort_key(finding: Finding):
    """Deterministic ordering: category, rule, file, line, id."""
    return (
        finding.category,
        finding.rule,
        finding.file or "",
        finding.line if finding.line is not None else -1,
        finding.id,
    )


def count_by(findings: Sequence[Finding], attribute: str) -> dict:
    counts: dict = {}
    for f in findings:
        key = getattr(f, attribute)
        name = key.name if isinstance(key, (Severity, Confidence)) else key
        counts[name] = counts.get(name, 0) + 1
    return counts
