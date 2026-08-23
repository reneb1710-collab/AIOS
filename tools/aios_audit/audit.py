"""Audit orchestration.

Runs every registered check with per-check exception isolation: a failing
check produces a HIGH finding describing the failure instead of aborting the
run.  The audit itself never modifies the repository.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import List, Optional

from .checks.base import all_checks, finding
from .context import AuditContext
from .model import Confidence, Finding, Severity, count_by, sort_key

try:
    from . import __version__ as _PACKAGE_VERSION
except ImportError:  # pragma: no cover - direct file execution fallback
    _PACKAGE_VERSION = "1.1.0"


@dataclass
class AuditReport:
    repo: str
    findings: List[Finding] = field(default_factory=list)
    files_scanned: int = 0
    checks_run: int = 0
    check_errors: List[str] = field(default_factory=list)
    duration_seconds: float = 0.0
    baseline_errors: List[str] = field(default_factory=list)
    comparison: Optional[dict] = None

    @property
    def by_severity(self) -> dict:
        return count_by(self.findings, "severity")

    @property
    def by_category(self) -> dict:
        return count_by(self.findings, "category")

    def to_dict(self) -> dict:
        ordered = sorted(self.findings, key=sort_key)
        payload = {
            "tool": "aios-audit",
            "version": _PACKAGE_VERSION,
            "repo": self.repo.replace("\\", "/"),
            "summary": {
                "total": len(ordered),
                "by_severity": self.by_severity,
                "by_category": self.by_category,
                "files_scanned": self.files_scanned,
                "checks_run": self.checks_run,
            },
            "findings": [f.to_dict() for f in ordered],
        }
        if self.comparison is not None or self.baseline_errors:
            # Additive baseline-mode sections; the v1 contract above is unchanged.
            payload["baseline"] = {
                "errors": list(self.baseline_errors),
                "comparison": self.comparison,
            }
        return payload


def run_audit(repo) -> AuditReport:
    report = AuditReport(repo=str(repo))
    started = time.perf_counter()
    ctx = AuditContext.build(repo)
    report.files_scanned = len(ctx.docs)
    findings: List[Finding] = []

    checks = all_checks()
    report.checks_run = len(checks)
    for check in checks:
        try:
            results = check.func(ctx)
            if results:
                findings.extend(results)
        except Exception as exc:  # noqa: BLE001 - isolation is the feature
            message = f"{check.name}: {type(exc).__name__}: {exc}"
            report.check_errors.append(message)
            findings.append(
                finding(
                    "CHECK-ERROR",
                    check.category,
                    Severity.HIGH,
                    Confidence.HIGH,
                    f"Internal checker error in {check.name!r}; the category result is incomplete.",
                    evidence=[message],
                    suggestion="Report this as a bug in aios-audit; other categories remain valid.",
                )
            )

    report.findings = sorted(findings, key=sort_key)
    report.duration_seconds = time.perf_counter() - started
    return report


__all__ = ["AuditReport", "run_audit"]
