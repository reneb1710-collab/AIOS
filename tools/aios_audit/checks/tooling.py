"""Category TOOLING — auditor tooling-configuration health."""

from __future__ import annotations

from ..model import Confidence, Severity
from .base import finding, register


@register("tooling-config", "TOOLING")
def check_tooling_config(ctx) -> list:
    findings = []
    for error in getattr(ctx, "config_errors", ()):
        findings.append(
            finding(
                "TOOL-CONFIG",
                "TOOLING",
                Severity.MEDIUM,
                Confidence.HIGH,
                f"Auditor configuration problem: {error}",
                file="aios-audit.json",
                evidence=[error],
                suggestion="Fix or remove aios-audit.json; a broken configuration must not silently change audit behavior.",
            )
        )
    return findings


__all__ = ["check_tooling_config"]
