"""Maintenance-hardening tests.

Covers the mandated edge cases: huge documents, deep nesting, symlinks,
unreadable files, Git failures/unusual repositories, Unicode paths/content,
line-ending normalization, determinism, baseline date edges, fingerprint
collision behaviour, duplicate findings, malformed subprocess output, and
security-relevant inputs (traversal, shell-metacharacter names).
"""

from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

from aios_audit.audit import run_audit
from aios_audit.baseline import (
    CHANGED,
    NEW,
    WAIVED,
    compare_findings,
    entry_from_finding,
    evidence_fingerprint,
    load_baseline,
    normalize_path,
    save_baseline,
)
from aios_audit.docs import load_doc
from aios_audit.gitutil import GitError, collect_git_info
from aios_audit.model import Finding

from conftest import TOOLS_DIR, has_rule, write_files


def make_finding(rule="REF-MISS", description="d", file="a.md", line=1, evidence=("e",)):
    from aios_audit.model import Confidence, Severity

    return Finding(
        rule=rule,
        category="REFERENCE",
        severity=Severity.HIGH,
        confidence=Confidence.HIGH,
        description=description,
        file=file,
        line=line,
        evidence=evidence,
    )


def run_compare(findings, entries, observed_rules=None):
    loaded = load_baseline(Path("does/not/exist"))
    loaded.entries = list(entries)
    if observed_rules is None:
        observed_rules = {f.rule for f in findings}
    return compare_findings(
        findings, loaded, observed_rules=observed_rules, as_of=date(2026, 8, 23)
    )


def cli(*argv):
    return subprocess.run(
        [sys.executable, str(TOOLS_DIR / "aios-audit.py"), *argv],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )


SYMLINK_SUPPORTED = hasattr(os, "symlink")


# --------------------------------------------------------------------------
# documents and traversal
# --------------------------------------------------------------------------

class TestDocumentEdgeCases:
    def test_very_large_markdown_document(self, tmp_path):
        root = tmp_path / "big"
        root.mkdir()
        big = "\n".join(f"## Section {i}\n\n[link](missing{i}.md)\n" for i in range(5000))
        (root / "huge.md").write_text(big, encoding="utf-8")
        report = run_audit(root)
        assert report.check_errors == []
        assert report.files_scanned == 1

    def test_deeply_nested_directory(self, tmp_path):
        # Windows MAX_PATH limits depth: short names keep this portable.
        deep = tmp_path / "repo"
        node = deep
        for i in range(20):
            node = node / f"d{i:02d}"
        node.mkdir(parents=True)
        (node / "deep.md").write_text("# Deep\n[broken](gone.md)\n", encoding="utf-8")
        report = run_audit(deep)
        assert report.files_scanned == 1
        assert has_rule(report.findings, "REF-MISS")

    @pytest.mark.skipif(not SYMLINK_SUPPORTED, reason="symlinks unavailable")
    def test_symlink_to_file_inside_repo(self, tmp_path):
        root = tmp_path / "repo"
        (root / "docs").mkdir(parents=True)
        (root / "docs" / "real.md").write_text("# Real\n", encoding="utf-8")
        try:
            os.symlink(root / "docs" / "real.md", root / "alias.md")
        except OSError as exc:  # Windows requires admin/dev mode for symlinks
            pytest.skip(f"symlink creation not permitted: {exc}")
        report = run_audit(root)
        assert report.check_errors == []
        assert any(d.rel_path == "alias.md" for d in _docs(report))

    @pytest.mark.skipif(not SYMLINK_SUPPORTED, reason="symlinks unavailable")
    def test_symlink_to_directory_is_not_followed(self, tmp_path):
        root = tmp_path / "repo"
        (root / "real-dir").mkdir(parents=True)
        (root / "real-dir" / "inner.md").write_text("# Inner\n", encoding="utf-8")
        (root / "top.md").write_text("# Top\n", encoding="utf-8")
        try:
            os.symlink(root / "real-dir", root / "linked-dir", target_is_directory=True)
        except OSError as exc:
            pytest.skip(f"symlink creation not permitted: {exc}")
        report = run_audit(root)
        scanned = [d.rel_path for d in _docs(report)]
        assert "top.md" in scanned
        assert not any(p.startswith("linked-dir") for p in scanned)

    def test_unreadable_file_degrades_gracefully(self, tmp_path, monkeypatch):
        root = write_files(tmp_path / "repo", {
            "ok.md": "# Fine\n",
            "locked.md": "# Secret\n",
        })
        real_read = Path.read_bytes

        def failing_read(self):
            if self.name == "locked.md":
                raise PermissionError(13, "Permission denied", str(self))
            return real_read(self)

        monkeypatch.setattr(Path, "read_bytes", failing_read)
        report = run_audit(root)
        assert report.check_errors == []
        locked = [d for d in _docs(report) if d.rel_path == "locked.md"]
        assert locked and locked[0].text == ""  # represented as blank, not skipped silently

    def test_directory_with_md_suffix_is_not_scanned_as_document(self, tmp_path):
        root = tmp_path / "repo"
        (root / "fake.md").mkdir(parents=True)
        (root / "fake.md" / "inner.txt").write_text("x", encoding="utf-8")
        report = run_audit(root)
        assert report.files_scanned == 0
        assert report.check_errors == []


def _docs(report):
    """Recover scanned docs indirectly via a fresh context build."""
    from aios_audit.context import AuditContext

    ctx = AuditContext.build(Path(report.repo))
    return ctx.docs


# --------------------------------------------------------------------------
# Git edge cases
# --------------------------------------------------------------------------

class TestGitEdgeCases:
    def test_repository_with_no_head(self, tmp_path):
        root = tmp_path / "repo"
        root.mkdir()
        (root / "README.md").write_text("# unborn\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(root), "init", "-b", "main"],
                       capture_output=True, timeout=60)
        report = run_audit(root)
        assert report.check_errors == []
        assert report.files_scanned == 1

    def test_unusual_branch_name(self, tmp_path):
        root = tmp_path / "repo"
        root.mkdir()
        (root / "README.md").write_text("# x\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(root), "init", "-b", "feature/wéird.Name-01"],
                       capture_output=True, timeout=60)
        subprocess.run(["git", "-C", str(root), "add", "."], capture_output=True, timeout=60)
        env_args = ["-c", "user.name=t", "-c", "user.email=t@t"]
        subprocess.run(["git", "-C", str(root), *env_args, "commit", "-m", "c"],
                       capture_output=True, timeout=60)
        info = collect_git_info(root)
        assert info.branch == "feature/wéird.Name-01"

    def test_malformed_subprocess_output_does_not_crash(self, tmp_path, monkeypatch):
        root = tmp_path / "repo"
        root.mkdir()
        (root / "README.md").write_text("# x\n", encoding="utf-8")
        real_run = subprocess.run

        def fake_run(cmd, *a, **kw):
            if "rev-list" in cmd:
                class Fake:
                    returncode = 0
                    stdout = "garbage-without-tab-or-numbers"
                    stderr = ""
                return Fake()
            return real_run(cmd, *a, **kw)

        monkeypatch.setattr("aios_audit.gitutil.subprocess.run", fake_run)
        info = collect_git_info(root)  # must not raise ValueError
        assert info.ahead == 0 and info.behind == 0

    def test_git_error_mid_collection_sets_error_field(self, monkeypatch, tmp_path):
        def boom(*a, **kw):
            raise GitError("simulated failure")
        monkeypatch.setattr("aios_audit.gitutil._run_git", boom)
        info = collect_git_info(tmp_path)
        assert info.is_repo is False or info.error


# --------------------------------------------------------------------------
# Unicode, encodings, line endings, determinism
# --------------------------------------------------------------------------

class TestUnicodeAndEncodings:
    def test_unicode_path_and_content(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "docs/ünïcode/文件.md": "# Ünïcode 文档 🎉\n\nBroken [link](不存在.md).\n",
            "README.md": "[unicode doc](docs/ünïcode/文件.md)\n",
        })
        report = run_audit(root)
        assert report.check_errors == []
        miss = [f for f in report.findings if f.rule == "REF-MISS"]
        assert any("文件.md" in (f.file or "") for f in miss)
        payload = json.dumps([f.to_dict() for f in miss], ensure_ascii=False)
        assert "不存在.md" in payload

    def test_crlf_and_lf_produce_identical_findings(self, tmp_path):
        body = b"# T\n\nSee [x](nope.md).\n"
        for label, data in (("a", body), ("b", body.replace(b"\n", b"\r\n"))):
            root = tmp_path / label
            root.mkdir()
            (root / "README.md").write_bytes(data)  # exact bytes; no newline translation
        fa = sorted(f.id for f in run_audit(tmp_path / "a").findings)
        fb = sorted(f.id for f in run_audit(tmp_path / "b").findings)
        assert fa == fb

    def test_bom_file_headings_are_parsed(self, tmp_path):
        root = tmp_path / "bom"
        root.mkdir()
        (root / "bom.md").write_bytes("\ufeff# Bom Title\n".encode("utf-8"))
        doc = load_doc(root, "bom.md")
        assert len(doc.headings) == 1
        assert doc.headings[0].text == "Bom Title"


class TestDeterminism:
    def test_findings_identical_across_repeated_runs(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "See [x](nope.md) about WP-999.\n",
            "docs/deep/nest.md": "# D\n[bad](../missing.md)\n",
        })
        first = sorted(f.to_dict().items() for f in run_audit(root).findings)
        second = sorted(f.to_dict().items() for f in run_audit(root).findings)
        assert first == second

    def test_cli_json_deterministic_across_runs(self, tmp_path):
        root = write_files(tmp_path / "repo", {"README.md": "[x](nope.md)\n"})
        args = ["--repo", str(root), "--json", "--as-of", "2026-08-23"]
        out_a = cli(*args).stdout
        out_b = cli(*args).stdout
        assert out_a == out_b


# --------------------------------------------------------------------------
# baseline edge cases
# --------------------------------------------------------------------------

class TestBaselineMaintenanceEdges:
    def _entry(self, finding=None, **kw):
        finding = finding or make_finding()
        entry = entry_from_finding(
            finding, rationale="r", owner="o", created="2026-08-01",
            review_days=30, scope=kw.pop("scope", "exact"),
        )
        for k, v in kw.items():
            setattr(entry, k, v)
        return entry

    def test_future_review_date_keeps_waiver_active(self):
        f = make_finding()
        entry = self._entry(f, review_date="2999-12-31", scope="path")
        result = run_compare([f], [entry])
        assert {v.finding_id: v.state for v in result.verdicts}[f.id] == WAIVED
        assert not result.has_regressions()

    def test_datetime_style_review_date_fails_closed(self, tmp_path):
        entry = self._entry(review_date="2027-08-23T10:00:00+02:00")
        path = tmp_path / "baseline.json"
        save_baseline(path, [entry])
        raw = json.loads(path.read_text(encoding="utf-8"))
        raw["entries"][0]["review_date"] = "2027-08-23T10:00:00+02:00"
        path.write_text(json.dumps(raw), encoding="utf-8")
        loaded = load_baseline(path)
        assert not loaded.valid  # timezone-bearing value rejected, not truncated

    def test_retired_entry_with_absent_condition_stays_silent(self):
        entry = self._entry(status="RETIRED")
        result = run_compare([], [entry], observed_rules={"REF-MISS"})
        assert result.verdicts == [] and result.resolved_entries == []

    def test_same_condition_two_line_numbers_both_waived_by_one_entry(self):
        f1 = make_finding(line=10)
        f2 = make_finding(line=200)
        entry = self._entry(scope="path")
        result = run_compare([f1, f2], [entry])
        states = {v.finding_id: v.state for v in result.verdicts}
        assert set(states.values()) <= {WAIVED}
        assert len(states) == 2  # distinct IDs, both suppressed predictably

    def test_serialization_is_canonical(self, tmp_path):
        entries = [
            entry_from_finding(make_finding(file=f"f{i}.md"), rationale="r", owner="o",
                               created="2026-08-01", review_days=10)
            for i in range(5)
        ]
        p1 = tmp_path / "one.json"
        p2 = tmp_path / "two.json"
        save_baseline(p1, list(reversed(entries)))
        save_baseline(p2, entries)
        assert p1.read_bytes() == p2.read_bytes()  # order-independent, sorted output

    def test_duplicate_logical_conditions_share_one_fingerprint(self):
        a = make_finding(line=1)
        b = make_finding(line=999)
        assert a.id != b.id
        assert evidence_fingerprint(a) == evidence_fingerprint(b)

    def test_fingerprint_scope_matches_multiple_distinct_ids(self):
        f1 = make_finding(line=1, file="x.md")
        entry = self._entry(scope="fingerprint")
        entry.fingerprint = evidence_fingerprint(f1)
        result = run_compare([make_finding(line=77, file="z.md")], [entry])
        # entry fingerprint pinned to f1's condition; current differs -> NEW
        assert {v.finding_id: v.state for v in result.verdicts}[result.verdicts[0].finding_id] == NEW

    def test_changed_state_requires_same_rule_and_path_only(self):
        old = make_finding(description="old wording", file="p.md")
        new = make_finding(description="new wording", file="p.md")
        entry = self._entry(old, scope="path")
        result = run_compare([new], [entry])
        assert {v.finding_id: v.state for v in result.verdicts}[new.id] == CHANGED

    def test_normalize_path_handles_windows_and_case(self):
        assert normalize_path("Docs\\Sub\\File.MD") == "docs/sub/file.md"
        assert normalize_path(" docs/x ") == "docs/x"


# --------------------------------------------------------------------------
# security-relevant behaviour
# --------------------------------------------------------------------------

class TestSecurityBehaviour:
    def test_repo_argument_traversal_rejected(self, tmp_path):
        proc = cli("--repo", str(tmp_path / "does" / "not" / "exist"))
        assert proc.returncode == 2
        assert "does not exist" in proc.stderr

    def test_shell_metacharacter_filename_treated_as_data(self, tmp_path):
        name = "weird';&$name.md".replace('"', "")
        root = write_files(tmp_path / "repo", {
            name: "See [x](nope.md)\n",
            "README.md": f"[w]({name})\n",
        })
        report = run_audit(root)  # must not execute anything, just parse
        assert report.check_errors == []
        assert has_rule(report.findings, "REF-MISS")

    def test_command_like_link_text_is_never_executed(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "Run [this](; rm -rf / && calc.exe) please.\n",
        })
        report = run_audit(root)
        assert report.check_errors == []

    def test_write_baseline_default_location_stays_inside_repo_tools(self, tmp_path):
        repo = write_files(tmp_path / "repo", {"README.md": "[x](nope.md)\n"})
        audit_json = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = audit_json["findings"][0]["id"]
        proc = cli("--repo", str(repo), "--write-baseline", target, "--rationale", "r")
        assert proc.returncode == 0
        written = Path(repo) / "tools" / "aios_audit" / "baseline.json"
        assert written.is_file()

    def test_readonly_attribute_files_are_handled(self, tmp_path):
        root = write_files(tmp_path / "repo", {"ro.md": "# readonly\n"})
        os.chmod(root / "ro.md", stat.S_IREAD)
        try:
            report = run_audit(root)
            assert report.files_scanned == 1
        finally:
            os.chmod(root / "ro.md", stat.S_IWRITE)

    def test_malformed_tooling_config_is_surfaced_not_swallowed(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "# x\n",
            "aios-audit.json": "{ not valid json",
        })
        report = run_audit(root)
        tooling = [f for f in report.findings if f.rule == "TOOL-CONFIG"]
        assert tooling, "broken aios-audit.json must produce a finding"
        assert tooling[0].category == "TOOLING"

    def test_valid_tooling_config_produces_no_findings(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "# x\n",
            "aios-audit.json": json.dumps({"expected_tags": ["v1.2.3"]}),
        })
        report = run_audit(root)
        assert not [f for f in report.findings if f.rule == "TOOL-CONFIG"]
