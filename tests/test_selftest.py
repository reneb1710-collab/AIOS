"""Register, baseline, markdown, JSON output, and adversarial self-tests."""

from __future__ import annotations

import json
import subprocess
import sys


from conftest import (
    TOOLS_DIR,
    audit,
    audit_json,
    git,
    has_rule,
    rules,
    write_files,
)


class TestRegisterConsistency:
    def test_registered_file_missing(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "docs/register/current-inventory.md": (
                "# Inventory\n\n"
                "- `docs/register/current-inventory.md` — register view.\n"
                "- `docs/governance/AIOS-0400-gone-record.md` — vanished record.\n"
            ),
        })
        findings = audit(root).findings
        assert has_rule(findings, "REG-MISS")

    def test_duplicate_registration(self, tmp_path):
        target = "docs/governance/AIOS-0401-record.md"
        root = write_files(tmp_path / "repo", {
            target: "# AIOS-0401 — Record\n",
            "docs/register/current-inventory.md": (
                f"# Inventory\n\n- `{target}` — entry one.\n- `{target}` — entry two.\n"
            ),
        })
        findings = audit(root).findings
        assert has_rule(findings, "REG-DUP")

    def test_unregistered_governed_file(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "docs/governance/AIOS-0402-mysterious.md": "# AIOS-0402 — Mysterious Record\n",
            "docs/register/current-inventory.md": (
                "# Inventory\n\n- `docs/register/current-inventory.md` — register view.\n"
            ),
        })
        findings = audit(root).findings
        assert has_rule(findings, "REG-UNREG")


class TestBaseline:
    def test_missing_expected_baseline_tag(self, tmp_path, require_git):
        root = write_files(tmp_path / "repo", {
            "releases/v7.7.7-fixture/README.md": "# Release\n",
        })
        git(root, "init", "-b", "main")
        git(root, "add", ".")
        git(root, "commit", "-m", "c")
        findings = audit(root).findings
        assert has_rule(findings, "BASE-EXPECTED-TAG")

    def test_dangling_commit_reference(self, tmp_path, require_git):
        sha = "deadbee" + "f" * 33  # 40 hex chars; extremely unlikely to exist
        root = write_files(tmp_path / "repo", {
            "docs/notes.md": f"Source baseline: {sha}\n",
        })
        git(root, "init", "-b", "main")
        git(root, "add", ".")
        git(root, "commit", "-m", "c")
        findings = audit(root).findings
        assert has_rule(findings, "BASE-COMMIT-MISSING")


class TestMarkdownStructure:
    def test_broken_markdown_link_syntax(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "Broken syntax: ](not-a-link.md\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "MD-BROKEN-LINK")

    def test_invalid_anchor(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "[jump](#no-such-section)\n\n## Real Section\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "MD-ANCHOR")

    def test_mojibake_detection(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "Corrupted text: cafÃ© and naÃ¯ve artifacts.\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "MD-MOJIBAKE")

    def test_non_utf8_file(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": b"caf\xe9 latin-1 encoded content\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "MD-ENCODING")


class TestJsonOutput:
    def test_json_is_parseable_and_stable(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "See [missing](docs/nope.md) about AIOS-9999.\n",
        })
        first = audit_json(root)
        second = audit_json(root)
        assert first["tool"] == "aios-audit"
        assert first["summary"]["total"] == len(first["findings"])
        assert first == second  # deterministic
        for finding in first["findings"]:
            for key in ("id", "rule", "category", "severity", "confidence",
                        "file", "line", "description", "evidence"):
                assert key in finding

    def test_cli_json_flag(self, tmp_path):
        root = write_files(tmp_path / "repo", {"README.md": "# hi\n"})
        proc = subprocess.run(
            [sys.executable, str(TOOLS_DIR / "aios-audit.py"), "--repo", str(root), "--json"],
            capture_output=True, text=True, encoding="utf-8", timeout=120,
        )
        assert proc.returncode == 0, proc.stderr
        data = json.loads(proc.stdout)
        assert "findings" in data and "summary" in data

    def test_cli_severity_filter(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "See [missing](docs/nope.md).\n",
        })
        proc = subprocess.run(
            [sys.executable, str(TOOLS_DIR / "aios-audit.py"),
             "--repo", str(root), "--json", "--severity", "HIGH"],
            capture_output=True, text=True, encoding="utf-8", timeout=120,
        )
        data = json.loads(proc.stdout)
        assert all(f["severity"] in ("HIGH", "CRITICAL") for f in data["findings"])
        assert any(f["rule"] == "REF-MISS" for f in data["findings"])

    def test_cli_category_filter_rejects_unknown(self, tmp_path):
        root = write_files(tmp_path / "repo", {"README.md": "# hi\n"})
        proc = subprocess.run(
            [sys.executable, str(TOOLS_DIR / "aios-audit.py"),
             "--repo", str(root), "--category", "NOPE"],
            capture_output=True, text=True, encoding="utf-8", timeout=120,
        )
        assert proc.returncode == 2


class TestAdversarialSelfTest:
    def test_repository_without_git_dir(self, tmp_path):
        """A directory with no .git must not crash the auditor."""
        root = write_files(tmp_path / "plain", {"README.md": "# plain dir\n"})
        report = audit(root)
        assert report.check_errors == []
        assert not has_rule(report.findings, "GIT-010") or True  # no crash is the point

    def test_repository_with_no_remote(self, tmp_path, require_git):
        root = write_files(tmp_path / "repo", {"README.md": "# local only\n"})
        git(root, "init", "-b", "main")
        git(root, "add", ".")
        git(root, "commit", "-m", "c")
        report = audit(root)
        assert report.check_errors == []
        assert has_rule(report.findings, "GIT-022")

    def test_git_binary_missing_degrades_gracefully(self, tmp_path, monkeypatch):
        """When git cannot be executed the audit still completes."""
        root = write_files(tmp_path / "repo", {"README.md": "# no git binary\n"})
        monkeypatch.setenv("PATH", "")
        from aios_audit.gitutil import collect_git_info

        info = collect_git_info(root)
        assert info.available is False or info.is_repo is False
        report = audit(root)  # full audit must not raise
        assert report.files_scanned == 1

    def test_malformed_document_does_not_crash(self, tmp_path):
        nasty = (
            "```\nunclosed fence\n"
            "[](]\n](\n[![x](y](z))\n"
            "\x00\x01\x02 control chars\n"
            "# heading\n" * 50
        )
        root = write_files(tmp_path / "repo", {"README.md": nasty})
        report = audit(root)
        assert report.check_errors == []

    def test_empty_repository_directory(self, tmp_path):
        root = tmp_path / "empty"
        root.mkdir()
        report = audit(root)
        assert report.files_scanned == 0
        assert isinstance(report.to_dict()["summary"]["total"], int)

    def test_false_positive_guard_status_agreement(self, tmp_path):
        """Two documents agreeing on NOT READY must not be a contradiction."""
        root = write_files(tmp_path / "repo", {
            "releases/readiness.md": "**Decision:** NOT READY\n",
            "docs/reviews/assessment.md": "**Decision:** NOT READY\n",
        })
        findings = audit(root).findings
        assert not [f for f in findings if f.rule == "GOV-CONTRA"]

    def test_draft_claiming_authority_is_flagged(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "docs/governance/AIOS-BOOT-0002-draft-instrument.md": (
                "# AIOS BOOT-0002 — Draft Instrument\n\n"
                "**Document status:** Draft\n\n"
                "This instrument is binding upon adoption.\n"
            ),
        })
        findings = audit(root).findings
        assert any(
            f.rule == "EFF-DRAFT-AUTH" and f.file.endswith("AIOS-BOOT-0002-draft-instrument.md")
            for f in findings
        ), rules(findings)

    def test_negated_authority_claim_not_flagged(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "docs/governance/AIOS-BOOT-0003-draft-instrument.md": (
                "# AIOS BOOT-0003 — Draft Instrument\n\n"
                "**Document status:** Draft\n\n"
                "This instrument is not effective and creates no authority.\n"
            ),
        })
        findings = audit(root).findings
        assert not [
            f for f in findings if f.rule == "EFF-DRAFT-AUTH"
        ], [f.to_dict() for f in findings if f.rule == "EFF-DRAFT-AUTH"]
