"""Packaging, entry-point, and documentation-contract tests.

Verifies the clean-clone adoption path: the package is installable,
both entry points work, declared metadata is consistent, and the
engineering documentation exists and covers the mandated topics.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "tools"


def run_env(cmd, **kw):
    env = dict(os.environ)
    # Make the package importable without installation (standalone mode).
    env["PYTHONPATH"] = str(TOOLS_DIR) + os.pathsep + env.get("PYTHONPATH", "")
    return subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8",
        errors="replace", timeout=300, env=env, **kw,
    )


class TestEntryPoints:
    def test_module_entry_point_help(self):
        proc = run_env([sys.executable, "-m", "aios_audit", "--help"])
        assert proc.returncode == 0
        assert "aios-audit" in proc.stdout
        assert "--fail-on-new" in proc.stdout

    def test_standalone_launcher_help(self):
        proc = run_env([sys.executable, str(REPO_ROOT / "tools" / "aios-audit.py"), "--help"])
        assert proc.returncode == 0

    def test_console_script_available_when_installed(self):
        if not shutil.which("aios-audit"):
            import pytest

            pytest.skip("aios-audit console script not installed in this environment")
        proc = subprocess.run(["aios-audit", "--list-categories"],
                              capture_output=True, text=True, timeout=120)
        assert proc.returncode == 0
        assert "REFERENCE" in proc.stdout

    def test_help_documents_exit_codes_and_examples(self):
        proc = run_env([sys.executable, "-m", "aios_audit", "--help"])
        assert "exit codes:" in proc.stdout.lower()
        assert "0  success" in proc.stdout
        assert "3  baseline failed validation" in proc.stdout


class TestPackagingMetadata:
    def _pyproject(self):
        return (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")

    def test_project_table_declared(self):
        text = self._pyproject()
        for needle in (
            '[project]',
            'name = "aios-audit"',
            'requires-python = ">=3.9"',
            '[project.scripts]',
            'aios-audit = "aios_audit.cli:main"',
            '[project.optional-dependencies]',
            'pytest',
            'ruff',
        ):
            assert needle in text, f"missing from pyproject.toml: {needle}"

    def test_version_consistency_between_package_and_pyproject(self):
        sys.path.insert(0, str(TOOLS_DIR))
        from aios_audit import __version__

        assert 'attr = "aios_audit.__version__"' in self._pyproject()
        # audit output must carry the same version
        from aios_audit.audit import AuditReport

        report = AuditReport(repo="x")
        assert report.to_dict()["version"] == __version__

    def test_zero_runtime_dependencies(self):
        project_section = self._pyproject().split("[project.optional-dependencies]")[0]
        assert "dependencies = []" in project_section


class TestDocumentationContract:
    """The clean-clone adoption path depends on tools/README.md existing."""

    def _readme(self) -> str:
        path = REPO_ROOT / "tools" / "README.md"
        assert path.is_file(), "tools/README.md missing: clean clones have no tooling docs"
        return path.read_text(encoding="utf-8")

    def test_documentation_covers_mandated_topics(self):
        doc = self._readme().lower()
        for topic in (
            "installation", "exit code", "--fail-on-new", "baseline",
            "fingerprint", "expiry", "pytest", "ruff", "limitation",
            "not an aios governance record",
        ):
            assert topic in doc, f"tools/README.md does not cover: {topic}"

    def test_documentation_distinguishes_tooling_from_governance(self):
        doc = self._readme()
        assert "governance record" in doc.lower()
        assert "creates no governance authority" in doc.lower()

    def test_ci_workflow_exists_and_smoke_tests_cli(self):
        wf = REPO_ROOT / ".github" / "workflows" / "tooling.yml"
        assert wf.is_file()
        text = wf.read_text(encoding="utf-8")
        for needle in ("pytest", "ruff check", "pip install -e", "fail-on-new"):
            assert needle in text
        # live audit must not fail CI merely because findings exist:
        assert "--fail-on HIGH" not in text and "--fail-on MEDIUM" not in text

    def test_json_output_reports_package_version(self):
        proc = run_env(
            [sys.executable, "-m", "aios_audit", "--repo", str(REPO_ROOT), "--json"]
        )
        data = json.loads(proc.stdout)
        from aios_audit import __version__

        assert data["version"] == __version__
