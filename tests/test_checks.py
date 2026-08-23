"""Git-state, reference, identifier, and status checks."""

from __future__ import annotations



from aios_audit.model import Severity

from conftest import (
    CLEAN_REPO_FILES,
    audit,
    git,
    has_rule,
    rules,
    write_files,
)


def _init_clean_repo(tmp_path):
    root = tmp_path / "repo"
    write_files(root, CLEAN_REPO_FILES)
    git(root, "init", "-b", "main")
    git(root, "add", ".")
    git(root, "commit", "-m", "initial")
    return root


class TestCleanRepository:
    def test_no_high_severity_findings(self, tmp_path, require_git):
        report = audit(_init_clean_repo(tmp_path))
        serious = [f for f in report.findings if f.severity >= Severity.HIGH]
        assert serious == [], [f.to_dict() for f in serious]

    def test_reports_branch_and_upstream_info(self, tmp_path, require_git):
        root = _init_clean_repo(tmp_path)
        report = audit(root)
        assert has_rule(report.findings, "GIT-003")
        # no remote configured: informational, not an error
        assert has_rule(report.findings, "GIT-022")


class TestDirtyRepository:
    def test_modified_tracked_file_is_detected(self, tmp_path, require_git):
        root = _init_clean_repo(tmp_path)
        (root / "README.md").write_text("# changed\n", encoding="utf-8")
        report = audit(root)
        assert has_rule(report.findings, "GIT-010")

    def test_untracked_file_is_detected(self, tmp_path, require_git):
        root = _init_clean_repo(tmp_path)
        (root / "notes.txt").write_text("scratch\n", encoding="utf-8")
        report = audit(root)
        assert has_rule(report.findings, "GIT-011")

    def test_detached_head(self, tmp_path, require_git):
        root = _init_clean_repo(tmp_path)
        head = git(root, "rev-parse", "HEAD").strip()
        git(root, "checkout", "--detach", head)
        report = audit(root)
        assert has_rule(report.findings, "GIT-002")


class TestReferences:
    def test_missing_reference_target(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "See [missing](docs/nope.md).\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "REF-MISS")

    def test_out_of_repo_reference(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "See [outside](../../etc/passwd.md).\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "REF-OUT")

    def test_windows_backslash_reference(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "See [x](docs\\governance\\a.md) and create docs/governance/a.md.\n",
            "docs/governance/a.md": "# ok\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "REF-BACKSLASH")


class TestIdentifiers:
    def test_duplicate_identifier_definitions(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "docs/governance/AIOS-0200-alpha.md":
                "# AIOS-0200 — Alpha Record\n\n**Document status:** Draft\n",
            "docs/architecture/AIOS-0200-beta.md":
                "# AIOS-0200 — Beta Record\n\n**Document status:** Draft\n",
        })
        findings = audit(root).findings
        dupes = [f for f in findings if f.rule == "ID-DUP" and "AIOS-0200" in f.description]
        assert dupes, rules(findings)

    def test_missing_identifier_target(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": (
                "This plan depends on AIOS-9999 and AIOS-9998 for delivery.\n"
                "AIOS-9999 is also referenced here.\n"
            ),
        })
        findings = audit(root).findings
        miss = [f for f in findings if f.rule == "ID-MISS"]
        assert any("AIOS-9999" in f.description for f in miss)

    def test_valid_duplicate_looking_references_are_not_defects(self, tmp_path):
        """The same defined identifier referenced many times must not be flagged."""
        target = (
            "docs/governance/AIOS-0300-real.md",
            "# AIOS-0300 — Real Record\n\n**Document status:** Draft\n",
        )
        root = write_files(tmp_path / "repo", {
            target[0]: target[1],
            "README.md": ("References AIOS-0300 twice: AIOS-0300 and again AIOS-0300.\n"),
        })
        findings = audit(root).findings
        dupes = [f for f in findings if f.rule == "ID-DUP"]
        missing = [f for f in findings if f.rule == "ID-MISS" and "AIOS-0300" in f.description]
        assert dupes == [] and missing == []

    def test_malformed_identifier(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "Work continues under WP-3 and wp-042.\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "ID-BAD")


class TestStatusConsistency:
    def test_contradictory_statuses_across_documents(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "docs/operations/programme-plan.md": (
                "# Programme Plan\n\n"
                "## WP-003 — Reference Architecture\n\n"
                "**Current status:** Not Started\n"
            ),
            "docs/architecture/wp003-architecture.md": (
                "# AIOS WP-003 — Foundations Reference Architecture\n\n"
                "**Architecture status:** Released\n"
            ),
        })
        findings = audit(root).findings
        contra = [
            f for f in findings
            if f.rule == "GOV-CONTRA" and "WP-003" in f.description
        ]
        assert contra, rules(findings)
        evidence = "\n".join(contra[0].evidence)
        assert "programme-plan.md" in evidence and "wp003-architecture.md" in evidence

    def test_consistent_statuses_are_not_reported(self, tmp_path):
        content = "**Current status:** In Progress\n"
        root = write_files(tmp_path / "repo", {
            "docs/operations/programme-plan.md": (
                "# Programme Plan\n\n## WP-004 — Requirements\n\n" + content
            ),
            "docs/operations/status-mirror.md": (
                "# Status Mirror\n\n## WP-004 — Requirements\n\n" + content
            ),
        })
        findings = audit(root).findings
        assert not [
            f for f in findings if f.rule == "GOV-CONTRA"
        ], [f.to_dict() for f in findings if f.rule == "GOV-CONTRA"]


class TestReviewTraceability:
    def test_review_record_completeness(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "docs/reviews/AIOS-REV-0500-orphan-review.md": "# AIOS-REV-0500 — Review\n\nFindings were recorded here.\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "REV-NO-REVIEWER")
        assert has_rule(findings, "REV-NO-DATE")

    def test_missing_review_record(self, tmp_path):
        root = write_files(tmp_path / "repo", {
            "README.md": "Accepted per REV-777 review decision.\n",
        })
        findings = audit(root).findings
        assert has_rule(findings, "REV-MISSING")
