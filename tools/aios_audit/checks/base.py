"""Check registry for the repository integrity auditor.

Each check is a callable ``(AuditContext) -> List[Finding]`` registered with a
stable rule-code prefix and one audit category.  The orchestrator isolates
every check: an unexpected exception becomes a HIGH finding instead of a
crash.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, List

from ..model import Confidence, Finding, Severity

CheckFunc = Callable[["AuditContext"], List[Finding]]  # noqa: F821


@dataclass
class Check:
    name: str
    category: str
    func: CheckFunc


_REGISTRY: List[Check] = []


def register(name: str, category: str) -> Callable[[CheckFunc], CheckFunc]:
    def decorator(func: CheckFunc) -> CheckFunc:
        _REGISTRY.append(Check(name=name, category=category, func=func))
        return func

    return decorator


def all_checks() -> List[Check]:
    return list(_REGISTRY)


def finding(
    rule: str,
    category: str,
    severity: Severity,
    confidence: Confidence,
    description: str,
    file=None,
    line=None,
    evidence=(),
    related_files=(),
    suggestion="",
) -> Finding:
    return Finding(
        rule=rule,
        category=category,
        severity=severity,
        confidence=confidence,
        description=description,
        file=file,
        line=line,
        evidence=tuple(evidence),
        related_files=tuple(related_files),
        suggestion=suggestion,
    )


__all__ = ["register", "all_checks", "finding", "Check"]
