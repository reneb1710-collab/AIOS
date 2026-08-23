"""Human-readable and JSON rendering."""

from __future__ import annotations

import json

from .audit import AuditReport
from .model import Severity, sort_key

_SEVERITY_ORDER = [Severity.CRITICAL, Severity.HIGH, Severity.MEDIUM, Severity.LOW, Severity.INFO]


def render_human(report: AuditReport, stream=None) -> str:
    out = []
    w = out.append
    w("aios-audit — repository integrity report")
    w(f"repository: {report.repo}")
    w(f"files scanned: {report.files_scanned}   checks run: {report.checks_run}   "
      f"runtime: {report.duration_seconds:.2f}s")
    if report.check_errors:
        w(f"checker errors (isolated): {len(report.check_errors)}")
    w("")

    ordered = sorted(report.findings, key=lambda f: (-f.severity.value,) + sort_key(f))
    state_by_id = {}
    if report.comparison:
        for item in report.comparison.get("findings", []):
            state_by_id[item["id"]] = item["state"]
    current_severity = None
    for f in ordered:
        if f.severity != current_severity:
            current_severity = f.severity
            w(f"== {current_severity.name} ==")
        location = ""
        if f.file:
            location = f" [{f.file}" + (f":{f.line}" if f.line else "") + "]"
        related = f"  (related: {', '.join(f.related_files)})" if f.related_files else ""
        state = state_by_id.get(f.id)
        state_tag = f"  <{state}>" if state else ""
        w("")
        w(f"{f.severity.name} [{f.id}] ({f.category}, confidence {f.confidence.name}){state_tag}")
        w(f"{f.description}{location}{related}")
        if f.evidence:
            w("Evidence:")
            for item in f.evidence[:8]:
                w(f"  - {item}")
        if f.suggestion:
            w(f"Investigate: {f.suggestion}")

    w("")
    w("Summary by severity:")
    for sev in _SEVERITY_ORDER:
        count = report.by_severity.get(sev.name, 0)
        w(f"  {sev.name:<8} {count}")
    w("Summary by category:")
    for category in sorted(report.by_category):
        w(f"  {category:<12} {report.by_category[category]}")
    w(f"  TOTAL        {len(report.findings)}")

    if report.baseline_errors:
        w("")
        w("BASELINE ERRORS (fail closed):")
        for err in report.baseline_errors:
            w(f"  - {err}")
    if report.comparison:
        states = report.comparison.get("states", {})
        w("")
        w("Baseline comparison (as of this run):")
        for state in ("NEW", "EXISTING", "WAIVED", "CHANGED", "RESOLVED", "REAPPEARED", "EXPIRED", "STALE"):
            w(f"  {state:<11} {states.get(state, 0)}")
        expired = report.comparison.get("expired_waivers", [])
        stale = report.comparison.get("stale_entries", [])
        resolved = report.comparison.get("resolved_entries", [])
        if expired:
            w(f"  EXPIRED waivers: {', '.join(expired)}")
        if stale:
            w(f"  STALE entries:   {', '.join(stale)}")
        if resolved:
            w(f"  RESOLVED entries: {', '.join(resolved[:20])}")

    text = "\n".join(out)
    if stream is not None:
        print(text, file=stream)
    return text


def render_json(report: AuditReport, indent: int = 2) -> str:
    return json.dumps(report.to_dict(), indent=indent, ensure_ascii=False, sort_keys=False)


__all__ = ["render_human", "render_json"]
