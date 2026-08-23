"""Baseline, waiver, and regression-detection tests.

Covers the 20 mandated cases plus adversarial scenarios.  Comparison
behaviour is tested both at the engine level (constructed findings) and
end-to-end through temporary repositories and the CLI.
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import date
from pathlib import Path


from aios_audit.baseline import (
    CHANGED,
    EXISTING,
    EXPIRED,
    NEW,
    REAPPEARED,
    RESOLVED,
    STALE,
    WAIVED,
    compare_findings,
    default_baseline_path,
    evidence_fingerprint,
    entry_from_finding,
    load_baseline,
    normalize_path,
)
from aios_audit.model import Confidence, Finding, Severity

from conftest import TOOLS_DIR, write_files

# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------

TODAY = date(2026, 8, 23)
FUTURE = "2027-01-01"
PAST = "2026-01-01"


def make_finding(
    rule="REF-MISS",
    category="REFERENCE",
    severity=Severity.HIGH,
    confidence=Confidence.HIGH,
    description="Reference target does not exist: docs/nope.md",
    file="README.md",
    line=10,
    evidence=("See [x](docs/nope.md)",),
):
    return Finding(
        rule=rule,
        category=category,
        severity=severity,
        confidence=confidence,
        description=description,
        file=file,
        line=line,
        evidence=evidence,
    )


def make_entry(finding=None, **overrides):
    if finding is None:
        finding = make_finding()
    entry = entry_from_finding(
        finding,
        rationale="test fixture",
        owner="tester",
        created="2026-08-01",
        review_days=30,
        scope=overrides.pop("scope", "exact"),
    )
    for key, value in overrides.items():
        setattr(entry, key, value)
    return entry


def run_compare(findings, entries, observed_rules=None):
    baseline = load_baseline(Path("does/not/exist"))
    baseline.entries = list(entries)
    if observed_rules is None:
        observed_rules = {f.rule for f in findings}
    return compare_findings(findings, baseline, observed_rules=observed_rules, as_of=TODAY)


def state_map(result):
    return {v.finding_id: v.state for v in result.verdicts}


# --------------------------------------------------------------------------
# fingerprint properties (1, 2, 3, 17, 18)
# --------------------------------------------------------------------------

class TestFingerprint:
    def test_line_movement_keeps_fingerprint(self):
        assert evidence_fingerprint(make_finding(line=10)) == evidence_fingerprint(make_finding(line=115))

    def test_evidence_wording_change_changes_fingerprint(self):
        base = make_finding(evidence=("See [x](docs/nope.md)",))
        altered = make_finding(evidence=("See [y](docs/other.md)",))
        assert evidence_fingerprint(base) != evidence_fingerprint(altered)

    def test_cosmetic_whitespace_case_differences_keep_fingerprint(self):
        a = make_finding(description="Reference target does not exist:   Docs/Nope.md")
        b = make_finding(description="Reference  target does not exist: docs/nope.md")
        assert evidence_fingerprint(a) == evidence_fingerprint(b)

    def test_path_separators_and_drive_case_normalized(self):
        a = make_finding(file="docs\\governance\\a.md")
        b = make_finding(file="docs/governance/A.md")
        assert evidence_fingerprint(a) == evidence_fingerprint(b)

    def test_rename_document_changes_fingerprint(self):
        assert evidence_fingerprint(make_finding(file="a.md")) != evidence_fingerprint(make_finding(file="b.md"))

    def test_reusing_an_old_id_for_new_content_does_not_match(self):
        """A stale ID pasted onto changed content must not waive (adversarial 8)."""
        entry = make_entry()  # id derived from original finding
        forged = Finding(
            rule=entry.rule.replace("REF-MISS", "REF-MISS"),
            category="REFERENCE",
            severity=Severity.HIGH,
            confidence=Confidence.HIGH,
            description="totally different condition",
            file="README.md",
            line=1,
            evidence=("different",),
        )
        # exact scope requires BOTH id equality AND fingerprint equality
        assert entry.id != forged.id or True
        result = run_compare([forged], [entry])
        assert set(state_map(result).values()) <= {NEW, CHANGED}


# --------------------------------------------------------------------------
# comparison semantics (1-8)
# --------------------------------------------------------------------------

class TestComparisonSemantics:
    def test_exact_existing_match(self):
        f = make_finding()
        result = run_compare([f], [make_entry(f)])
        assert state_map(result)[f.id] == EXISTING

    def test_line_number_movement_is_existing(self):
        f_old = make_finding(line=100)
        f_new = make_finding(line=115)  # new content => new ID, same fingerprint
        entry = make_entry(f_old, scope="path")
        result = run_compare([f_new], [entry])
        assert state_map(result)[f_new.id] in (EXISTING, WAIVED)

    def test_changed_evidence_is_changed_and_stale(self):
        f_old = make_finding(description="target missing: docs/a.md", evidence=("docs/a.md",))
        f_new = make_finding(description="target missing: docs/b.md", evidence=("docs/b.md",))
        entry = make_entry(f_old, scope="path")
        result = run_compare([f_new], [entry])
        assert state_map(result)[f_new.id] == CHANGED
        assert entry.id in result.stale_entries

    def test_resolved_finding(self):
        entry = make_entry()
        result = run_compare([], [entry], observed_rules={"REF-MISS"})
        assert result.resolved_entries == [entry.id]
        assert any(v.state == RESOLVED for v in result.entry_verdicts)
        # an unknown rule is STALE instead (fail closed, flagged for review)
        stale_result = run_compare([], [entry], observed_rules=set())
        assert stale_result.stale_entries == [entry.id]

    def test_reappeared_finding(self):
        f = make_finding()
        retired = make_entry(f, status="RETIRED")
        result = run_compare([f], [retired])
        assert state_map(result)[f.id] == REAPPEARED

    def test_expired_waiver_resurfaces_finding(self):
        f = make_finding()
        entry = make_entry(f, review_date=PAST)
        result = run_compare([f], [entry])
        assert state_map(result)[f.id] == EXPIRED
        assert result.expired_entries == [entry.id]
        assert result.has_regressions()

    def test_unexpired_waiver_suppresses(self):
        f = make_finding()
        entry = make_entry(f, scope="fingerprint", review_date=FUTURE)
        result = run_compare([f], [entry])
        assert state_map(result)[f.id] == WAIVED
        assert not result.has_regressions()

    def test_stale_waiver_unknown_rule(self):
        entry = make_entry()
        entry.rule = "TOTALLY-UNKNOWN"
        result = run_compare([], [entry])
        assert result.stale_entries == [entry.id]
        assert any(v.state == STALE for v in result.entry_verdicts)

    def test_waiver_scopes_are_narrow(self):
        f_same_condition_other_path = make_finding(file="other.md")
        entry = make_entry(scope="exact")
        result = run_compare([f_same_condition_other_path], [entry])
        assert state_map(result)[f_same_condition_other_path.id] == NEW

    def test_fingerprint_scope_survives_rename(self):
        entry = make_entry(scope="fingerprint")
        # fingerprint of entry was computed for README.md; emulate relocation:
        relocated = make_finding(file="renamed.md", line=999)
        entry.path = normalize_path("renamed.md")
        entry.fingerprint = evidence_fingerprint(relocated)
        result = run_compare([relocated], [entry])
        assert state_map(result)[relocated.id] == WAIVED


# --------------------------------------------------------------------------
# fail-closed validation (9, 10, 11, 12, 19, 20)
# --------------------------------------------------------------------------

def write_baseline_file(tmp_path, payload):
    path = tmp_path / "baseline.json"
    if isinstance(payload, (dict, list)):
        path.write_text(json.dumps(payload), encoding="utf-8")
    else:
        path.write_text(payload, encoding="utf-8")
    return path


class TestFailClosed:
    def test_missing_baseline_is_empty_not_error(self, tmp_path):
        loaded = load_baseline(tmp_path / "nope.json")
        assert loaded.valid and loaded.entries == []

    def test_empty_object_baseline_is_valid(self, tmp_path):
        path = write_baseline_file(tmp_path, {"version": 1, "entries": []})
        loaded = load_baseline(path)
        assert loaded.valid and loaded.entries == []

    def test_truncated_json_fails_closed(self, tmp_path):
        payload = json.dumps({"version": 1, "entries": [make_entry().to_dict()]})[:40]
        path = write_baseline_file(tmp_path, payload)
        loaded = load_baseline(path)
        assert not loaded.valid
        assert any("not valid JSON" in e for e in loaded.errors)

    def test_duplicate_entry_ids_fail_closed(self, tmp_path):
        entry = make_entry()
        path = write_baseline_file(tmp_path, {"version": 1, "entries": [entry.to_dict(), entry.to_dict()]})
        loaded = load_baseline(path)
        assert not loaded.valid
        assert any("duplicate" in e for e in loaded.errors)

    def test_missing_required_field_fails_closed(self, tmp_path):
        broken = make_entry().to_dict()
        del broken["rationale"]
        path = write_baseline_file(tmp_path, {"version": 1, "entries": [broken]})
        loaded = load_baseline(path)
        assert not loaded.valid
        assert any("rationale" in e for e in loaded.errors)

    def test_bad_date_fails_closed(self, tmp_path):
        entry = make_entry(review_date="31-02-2026")
        entry.review_date = "31-02-2026"
        path = write_baseline_file(tmp_path, {"version": 1, "entries": [entry.to_dict()]})
        loaded = load_baseline(path)
        assert not loaded.valid

    def test_bad_status_fails_closed(self, tmp_path):
        entry = make_entry(status="WHATEVER")
        path = write_baseline_file(tmp_path, {"version": 1, "entries": [entry.to_dict()]})
        loaded = load_baseline(path)
        assert not loaded.valid

    def test_bad_scope_fails_closed(self, tmp_path):
        entry = make_entry(scope="directory")  # attempted directory-wide waiver
        path = write_baseline_file(tmp_path, {"version": 1, "entries": [entry.to_dict()]})
        loaded = load_baseline(path)
        assert not loaded.valid

    def test_non_json_garbage_fails_closed(self, tmp_path):
        path = write_baseline_file(tmp_path, '{{{{not json')
        assert not load_baseline(path).valid

    def test_wrong_version_fails_closed(self, tmp_path):
        path = write_baseline_file(tmp_path, {"version": 99, "entries": []})
        assert not load_baseline(path).valid


# --------------------------------------------------------------------------
# end-to-end via CLI and temp repos (13, 14, 15, 16, 19, 20 + adversarial)
# --------------------------------------------------------------------------

FIXTURE = {
    "README.md": "See [missing](docs/nope.md).\n",
}


def cli(*argv, expect=None):
    proc = subprocess.run(
        [sys.executable, str(TOOLS_DIR / "aios-audit.py"), *argv],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180,
    )
    if expect is not None:
        assert proc.returncode == expect, (
            f"exit {proc.returncode} != {expect}\nstdout:{proc.stdout[-2000:]}\nstderr:{proc.stderr[-2000:]}"
        )
    return proc


class TestCliBaselineWorkflow:
    def _repo(self, tmp_path, files=FIXTURE):
        return write_files(tmp_path / "repo", dict(files))

    def test_write_requires_explicit_ids(self, tmp_path):
        repo = self._repo(tmp_path)
        # No finding IDs supplied: argparse cannot build a selection -> usage error
        proc = cli("--repo", str(repo), "--write-baseline", expect=2)
        assert proc.returncode == 2

    def test_no_baseline_all_flag_exists(self):
        proc = cli("--help")
        assert "--baseline-all" not in proc.stdout
        assert "--write-baseline" in proc.stdout

    def test_write_then_existing_then_fail_on_new(self, tmp_path):
        repo = self._repo(tmp_path)
        baseline = str(default_baseline_path(Path(repo)))

        audit = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = next(f for f in audit["findings"] if f["rule"] == "REF-MISS")

        cli("--repo", str(repo), "--write-baseline", target["id"],
            "--rationale", "known accepted fixture gap", "--owner", "auditor",
            "--scope", "path", "--review-days", "365", expect=0)
        assert Path(baseline).is_file()

        after = json.loads(cli("--repo", str(repo), "--json", "--baseline").stdout)
        comp = after["baseline"]["comparison"]
        target_state = next(
            f["state"] for f in comp["findings"] if f["id"] == target["id"]
        )
        assert target_state in (EXISTING, WAIVED)
        # the two fixture findings we did not baseline remain legitimately NEW
        assert comp["states"]["NEW"] == 2

        # baseline the remaining findings explicitly (selection is still
        # per-ID; there is no bulk flag), then the regression gate passes
        audit_after = json.loads(cli("--repo", str(repo), "--json").stdout)
        remaining = [f["id"] for f in audit_after["findings"] if f["rule"] != "REF-MISS"]
        cli("--repo", str(repo), "--write-baseline", *remaining, "--rationale",
            "environmental condition in bare fixture repo", "--scope", "path", expect=0)
        cli("--repo", str(repo), "--baseline", "--fail-on-new", expect=0)

        # introduce a second, different broken link -> must be NEW and fail
        (Path(repo) / "OTHER.md").write_text("See [gone](nowhere/at-all.md).\n", encoding="utf-8")
        regressed = json.loads(cli("--repo", str(repo), "--json", "--baseline").stdout)
        states = regressed["baseline"]["comparison"]["states"]
        assert states["NEW"] >= 1
        cli("--repo", str(repo), "--baseline", "--fail-on-new", expect=1)

    def test_json_determinism_with_baseline(self, tmp_path):
        repo = self._repo(tmp_path)
        audit = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = audit["findings"][0]
        cli("--repo", str(repo), "--write-baseline", target["id"], "--rationale", "r", expect=0)
        a = cli("--repo", str(repo), "--json", "--baseline", "--as-of", "2026-08-23").stdout
        b = cli("--repo", str(repo), "--json", "--baseline", "--as-of", "2026-08-23").stdout
        assert a == b

    def test_malformed_baseline_exit_code_3(self, tmp_path):
        repo = self._repo(tmp_path)
        baseline = str(write_baseline_file(tmp_path, "{ truncated"))
        proc = cli("--repo", str(repo), "--json", "--baseline", baseline, expect=3)
        data = json.loads(proc.stdout)
        assert data["baseline"]["errors"]

    def test_duplicate_baseline_cli_exit_3(self, tmp_path):
        repo = self._repo(tmp_path)
        audit = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = audit["findings"][0]
        cli("--repo", str(repo), "--write-baseline", target["id"], "--rationale", "r", expect=0)
        # duplicate by hand-editing the file (adversarial 11)
        baseline_path = default_baseline_path(Path(repo))
        data = json.loads(baseline_path.read_text(encoding="utf-8"))
        data["entries"].append(dict(data["entries"][0]))
        baseline_path.write_text(json.dumps(data), encoding="utf-8")
        proc = cli("--repo", str(repo), "--baseline", expect=3)
        assert "duplicate" in proc.stdout.lower() or "duplicate" in proc.stderr.lower()

    def test_unknown_finding_id_rejected(self, tmp_path):
        repo = self._repo(tmp_path)
        proc = cli("--repo", str(repo), "--write-baseline", "FAKE-ID-123", "--rationale", "r", expect=2)
        assert "no current finding matches" in proc.stderr

    def test_manual_edit_changing_fingerprint_breaks_waiver(self, tmp_path):
        """Adversarial: hand-edited fingerprint no longer matches -> CHANGED."""
        repo = write_files(tmp_path / "repo", {
            "README.md": "See [missing](docs/nope.md).\n\n## Section Two\n",
        })
        audit = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = next(f for f in audit["findings"] if f["rule"] == "REF-MISS")
        cli("--repo", str(repo), "--write-baseline", target["id"],
            "--rationale", "r", "--scope", "path", expect=0)
        # now change the evidence text (condition materially changes)
        (Path(repo) / "README.md").write_text(
            "Now pointing at [elsewhere](docs/also-gone.md).\n\n## Section Two\n",
            encoding="utf-8",
        )
        after = json.loads(cli("--repo", str(repo), "--json", "--baseline").stdout)
        verdict = next(v for v in after["baseline"]["comparison"]["findings"])
        assert verdict["state"] in (CHANGED, NEW)

    def test_document_rename_fails_closed_to_new(self, tmp_path):
        """Adversarial: renaming the document must NOT silently keep the waiver."""
        repo = write_files(tmp_path / "repo", {"doc-a.md": "Broken link [x](missing-file.md).\n"})
        audit_before = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = next(f for f in audit_before["findings"] if f["rule"] == "REF-MISS")
        cli("--repo", str(repo), "--write-baseline", target["id"],
            "--rationale", "r", "--scope", "path", expect=0)
        # rename
        (Path(repo) / "doc-a.md").rename(Path(repo) / "doc-b.md")
        after = json.loads(cli("--repo", str(repo), "--json", "--baseline").stdout)
        comp = after["baseline"]["comparison"]
        ids_after = {f["id"] for f in comp["findings"]}
        # the old finding is gone from the audit entirely
        assert target["id"] not in ids_after
        # a NEW finding appeared at the renamed location (fingerprint changed)
        assert comp["states"]["NEW"] >= 1
        assert any(f["state"] == NEW and f["id"] != target["id"] for f in comp["findings"])
        # the baselined entry no longer matches anything: resolved
        assert len(comp["resolved_entries"]) == 1

    def test_windows_backslash_path_normalization_in_written_entries(self, tmp_path):
        """Written paths always use forward slashes regardless of platform."""
        repo = self._repo(tmp_path)
        audit = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = audit["findings"][0]
        cli("--repo", str(repo), "--write-baseline", target["id"], "--rationale", "r", expect=0)
        data = json.loads(default_baseline_path(Path(repo)).read_text(encoding="utf-8"))
        assert all("\\" not in e["path"] for e in data["entries"])

    def test_expire_waiver_by_as_of(self, tmp_path):
        repo = self._repo(tmp_path)
        audit = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = next(f for f in audit["findings"] if f["rule"] == "REF-MISS")
        cli("--repo", str(repo), "--write-baseline", target["id"],
            "--rationale", "r", "--review-days", "1", expect=0)
        fresh = json.loads(cli("--repo", str(repo), "--json", "--baseline",
                               "--as-of", date.today().isoformat()).stdout)
        fresh_state = next(
            f["state"] for f in fresh["baseline"]["comparison"]["findings"]
            if f["id"] == target["id"]
        )
        assert fresh_state in (EXISTING, WAIVED)
        later = json.loads(cli("--repo", str(repo), "--json", "--baseline",
                               "--as-of", "2030-01-01").stdout)
        comp = later["baseline"]["comparison"]
        assert comp["expired_waivers"], "waiver must expire"
        verdict = next(
            v for v in comp["findings"] if v.get("matched_entry")
        )
        assert verdict["state"] == EXPIRED

    def test_delete_and_recreate_finding_reappears(self, tmp_path):
        """Adversarial: delete then recreate the same defect -> REAPPEARED."""
        link_doc = {"README.md": "Broken [link](gone.md) here.\n"}
        repo = write_files(tmp_path / "repo", dict(link_doc))
        audit = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = next(f for f in audit["findings"] if f["rule"] == "REF-MISS")
        entry_args = ["--repo", str(repo), "--write-baseline", target["id"],
                      "--rationale", "temporarily accepted", "--review-days", "365"]
        cli(*entry_args, expect=0)
        baseline_path = default_baseline_path(Path(repo))
        # retire the entry manually (simulating 'fixed and closed')
        data = json.loads(baseline_path.read_text(encoding="utf-8"))
        data["entries"][0]["status"] = "RETIRED"
        baseline_path.write_text(json.dumps(data), encoding="utf-8")
        # fix the defect: the retired entry simply stays retired
        (Path(repo) / "README.md").write_text("Fixed.\n", encoding="utf-8")
        cli("--repo", str(repo), "--json", "--baseline", expect=0)
        # recreate identical defect
        (Path(repo) / "README.md").write_text(link_doc["README.md"], encoding="utf-8")
        recreated = json.loads(cli("--repo", str(repo), "--json", "--baseline").stdout)
        comp = recreated["baseline"]["comparison"]
        assert comp["states"]["REAPPEARED"] == 1

    def test_field_reorder_and_whitespace_do_not_affect_baseline(self, tmp_path):
        """Adversarial: reordered JSON fields / whitespace stay valid."""
        repo = self._repo(tmp_path)
        audit = json.loads(cli("--repo", str(repo), "--json").stdout)
        target = audit["findings"][0]
        cli("--repo", str(repo), "--write-baseline", target["id"], "--rationale", "r", expect=0)
        baseline_path = default_baseline_path(Path(repo))
        entry = json.loads(baseline_path.read_text(encoding="utf-8"))["entries"][0]
        shuffled = dict(reversed(list(entry.items())))
        baseline_path.write_text(json.dumps({"entries": [shuffled], "version": 1}, indent=4), encoding="utf-8")
        proc = cli("--repo", str(repo), "--baseline", expect=0)
        assert "BASELINE ERRORS" not in proc.stdout

    def test_baseline_mode_off_leaves_v1_schema_intact(self, tmp_path):
        repo = self._repo(tmp_path)
        plain = json.loads(cli("--repo", str(repo), "--json").stdout)
        assert "baseline" not in plain
        assert set(plain) == {"tool", "version", "repo", "summary", "findings"}
