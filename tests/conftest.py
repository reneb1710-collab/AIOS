"""Shared test configuration and fixture helpers.

Tests build temporary repository fixtures; only git-dependent tests invoke
git and are skipped automatically when git is unavailable.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS_DIR = Path(__file__).resolve().parents[1] / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from aios_audit.audit import run_audit  # noqa: E402

GIT_AVAILABLE = shutil.which("git") is not None


def write_files(root: Path, files: dict) -> Path:
    for rel, content in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")
    return root


def audit(root: Path):
    return run_audit(root)


def audit_json(root: Path) -> dict:
    report = run_audit(root)
    return report.to_dict()


def rules(findings):
    return {f.rule for f in findings}


def has_rule(report_or_findings, rule: str) -> bool:
    findings = report_or_findings.findings if hasattr(report_or_findings, "findings") else report_or_findings
    return any(f.rule == rule for f in findings)


def git(repo: Path, *args: str) -> str:
    env_args = ["-c", "user.name=Audit Test", "-c", "user.email=audit@example.com",
                "-c", "commit.gpgsign=false"]
    proc = subprocess.run(
        ["git", "-C", str(repo), *env_args, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
    )
    assert proc.returncode == 0, f"git {args} failed: {proc.stderr}"
    return proc.stdout


@pytest.fixture(scope="session")
def require_git():
    if not GIT_AVAILABLE:
        pytest.skip("git is not available")


CLEAN_REPO_FILES = {
    "README.md": (
        "# Fixture Repository\n\n"
        "See the [governance record](docs/governance/AIOS-0100-example-record.md).\n"
    ),
    "docs/governance/AIOS-0100-example-record.md": (
        "# AIOS-0100 — Example Governance Record\n\n"
        "**Document status:** Draft\n\n"
        "Body text without authority claims.\n"
    ),
    "docs/register/current-inventory.md": (
        "# Inventory\n\n"
        "- `docs/register/current-inventory.md` — register view.\n"
        "- `docs/governance/AIOS-0100-example-record.md` — example record.\n"
    ),
}
