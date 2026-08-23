"""Command-line interface for aios-audit.

Usage:
    python tools/aios-audit.py [--repo PATH] [options]

Options:
    --repo PATH          Repository to audit (default: current directory)
    --json               Machine-readable JSON output
    --severity LEVEL     Minimum severity to report: INFO|LOW|MEDIUM|HIGH|CRITICAL
    --category NAME      Only findings for one category (e.g. GIT, REGISTER)
    --list-categories    Print the audit categories and exit

Baseline / regression options (tooling configuration, not governance):
    --baseline [FILE]    Compare findings against the baseline file
                         (default: <repo>/tools/aios_audit/baseline.json)
    --write-baseline ID [ID...]
                         Add baseline entries for explicitly selected finding
                         IDs only; requires --rationale.  There is deliberately
                         no option to baseline every finding at once.
    --rationale TEXT     Required with --write-baseline
    --owner NAME         Owner/reviewer recorded in written entries
    --scope SCOPE        exact | path | fingerprint (default: path)
    --review-days N      Entry review horizon (default: 90)
    --as-of DATE         Evaluate expiry against DATE (YYYY-MM-DD) instead of
                         today; keeps comparisons deterministic
    --fail-on-new        Exit 1 when NEW, CHANGED, REAPPEARED, or EXPIRED
                         comparison states exist

Exit codes:
    0 success · 1 regression detected (--fail-on-new) · 2 usage error
    3 baseline failed validation (fail closed)
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from .audit import AuditReport, run_audit
from .baseline import (
    DEFAULT_BASELINE_RELPATH,
    compare_findings,
    default_baseline_path,
    entry_from_finding,
    load_baseline,
    save_baseline,
)
from .model import CATEGORIES, Severity
from .report import render_human, render_json

EXIT_OK = 0
EXIT_REGRESSION = 1
EXIT_USAGE = 2
EXIT_BASELINE_INVALID = 3


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aios-audit",
        description=(
            "Read-only repository integrity auditor for AIOS.\n"
            "Engineering tooling: findings are observations, not governance decisions."
        ),
        epilog=(
            "examples:\n"
            "  aios-audit --repo . --json\n"
            "  aios-audit --repo . --baseline\n"
            "  aios-audit --repo . --baseline --fail-on-new        # CI regression gate\n"
            "  aios-audit --write-baseline <FINDING-ID> --rationale \"why\"\n"
            "\n"
            "exit codes:\n"
            "  0  success (findings may exist; nothing failed)\n"
            "  1  regression (--fail-on-new) or findings above --fail-on threshold\n"
            "  2  usage error (bad arguments, unknown finding ID)\n"
            "  3  baseline failed validation (fail closed)\n"
            "\n"
            "documentation: tools/README.md"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--repo", default=".", help="repository path to audit (default: current directory)")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    parser.add_argument("--severity", default=None, metavar="LEVEL",
                        help="minimum severity to include (INFO, LOW, MEDIUM, HIGH, CRITICAL)")
    parser.add_argument("--category", default=None, metavar="NAME",
                        help="only show findings in this category")
    parser.add_argument("--fail-on", default=None, metavar="SEVERITY",
                        help="exit with code 1 when findings at or above SEVERITY exist")
    parser.add_argument("--list-categories", action="store_true", help="list categories and exit")
    parser.add_argument("--baseline", nargs="?", const=DEFAULT_BASELINE_RELPATH, default=None,
                        metavar="FILE", help="compare findings against this baseline file")
    parser.add_argument("--write-baseline", nargs="+", default=None, metavar="FINDING_ID",
                        help="add baseline entries for these explicitly selected finding IDs")
    parser.add_argument("--rationale", default=None, metavar="TEXT",
                        help="required with --write-baseline; why this finding is accepted")
    parser.add_argument("--owner", default="unassigned", metavar="NAME",
                        help="owner/reviewer recorded in written entries")
    parser.add_argument("--scope", default="path", choices=("exact", "path", "fingerprint"),
                        help="waiver scope for written entries (default: path)")
    parser.add_argument("--review-days", type=int, default=90, metavar="N",
                        help="entry review horizon in days (default: 90)")
    parser.add_argument("--as-of", default=None, metavar="DATE",
                        help="evaluate waiver expiry against YYYY-MM-DD instead of today")
    parser.add_argument("--fail-on-new", action="store_true",
                        help="exit 1 when NEW/CHANGED/REAPPEARED/EXPIRED states exist (requires --baseline)")
    return parser


def _resolve_date(as_of: str | None):
    if as_of is None:
        return date.today()
    try:
        return date.fromisoformat(as_of)
    except ValueError:
        raise ValueError(f"invalid --as-of date {as_of!r} (expected YYYY-MM-DD)") from None


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.list_categories:
        for category in CATEGORIES:
            print(category)
        return 0

    try:
        as_of = _resolve_date(args.as_of)
    except ValueError as exc:
        print(f"aios-audit: error: {exc}", file=sys.stderr)
        return EXIT_USAGE

    if args.write_baseline and not args.rationale:
        print(
            "aios-audit: error: --write-baseline requires an explicit --rationale "
            "(baselining must be deliberate)",
            file=sys.stderr,
        )
        return EXIT_USAGE
    if args.write_baseline and args.review_days < 1:
        print(
            "aios-audit: error: --review-days must be at least 1 "
            "(a non-positive horizon would write instantly expired waivers)",
            file=sys.stderr,
        )
        return EXIT_USAGE
    if args.fail_on_new and args.baseline is None:
        print("aios-audit: error: --fail-on-new requires --baseline", file=sys.stderr)
        return EXIT_USAGE

    try:
        min_severity = Severity.parse(args.severity) if args.severity else Severity.INFO
    except ValueError as exc:
        print(f"aios-audit: error: {exc}", file=sys.stderr)
        return EXIT_USAGE
    if args.category:
        wanted = args.category.strip().upper()
        if wanted not in CATEGORIES:
            print(
                f"aios-audit: error: unknown category {args.category!r}; "
                f"valid: {', '.join(CATEGORIES)}",
                file=sys.stderr,
            )
            return EXIT_USAGE

    repo = Path(args.repo)
    if not repo.exists():
        print(f"aios-audit: error: repository path does not exist: {repo}", file=sys.stderr)
        return EXIT_USAGE
    if not repo.is_dir():
        print(f"aios-audit: error: repository path is not a directory: {repo}", file=sys.stderr)
        return EXIT_USAGE

    # Windows consoles default to legacy code pages; force safe UTF-8 output.
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        if stream is not None and hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass

    report = run_audit(repo)

    # ---- baseline write mode (explicit selection only) --------------------
    if args.write_baseline is not None:
        return _write_baseline(repo, report, args)

    baseline_file = None
    loaded = None
    comparison_dict = None
    baseline_failed_closed = False
    if args.baseline is not None:
        baseline_file = Path(args.baseline)
        # A bare --baseline uses the repository default location, where a
        # missing file legitimately means "empty baseline".  An explicitly
        # named file that does not exist is an operator error: silently
        # treating it as empty would make automation believe the gate
        # passed without any waivers applying (fail closed instead).
        explicit_path = args.baseline != DEFAULT_BASELINE_RELPATH
        if not baseline_file.is_absolute() and not explicit_path:
            baseline_file = default_baseline_path(repo)
        loaded = load_baseline(baseline_file)
        if explicit_path and not baseline_file.is_file():
            report.baseline_errors = [f"baseline file not found: {baseline_file}"]
            loaded.errors.append(report.baseline_errors[0])
        if not loaded.valid:
            baseline_failed_closed = True
            report.baseline_errors = list(loaded.errors)
        else:
            observed_rules = {f.rule for f in report.findings}
            comparison = compare_findings(report.findings, loaded, observed_rules=observed_rules, as_of=as_of)
            comparison_dict = comparison.to_dict()
            report.comparison = comparison_dict

    findings = [
        f for f in report.findings
        if f.severity >= min_severity and (not args.category or f.category == args.category.strip().upper())
    ]

    view = AuditReport(repo=report.repo)
    view.findings = findings
    view.files_scanned = report.files_scanned
    view.checks_run = report.checks_run
    view.check_errors = report.check_errors
    view.duration_seconds = report.duration_seconds
    view.baseline_errors = report.baseline_errors
    view.comparison = report.comparison

    if args.json:
        print(render_json(view))
    else:
        render_human(view, stream=sys.stdout)

    if baseline_failed_closed:
        print(
            "aios-audit: error: baseline failed validation; refusing to evaluate (fail closed)",
            file=sys.stderr,
        )
        return EXIT_BASELINE_INVALID

    if args.fail_on_new:

        counts = (report.comparison or {}).get("states", {})
        regression = any(counts.get(state, 0) for state in ("NEW", "CHANGED", "REAPPEARED", "EXPIRED"))
        if regression:
            return EXIT_REGRESSION

    if args.fail_on:
        try:
            threshold = Severity.parse(args.fail_on)
        except ValueError as exc:
            print(f"aios-audit: error: {exc}", file=sys.stderr)
            return EXIT_USAGE
        if any(f.severity >= threshold for f in findings):
            return EXIT_REGRESSION
    return EXIT_OK


def _write_baseline(repo: Path, report: AuditReport, args) -> int:
    """Add entries for explicitly selected finding IDs; never auto-select."""
    selected = []
    unknown = []
    index_by_id = {}
    for f in report.findings:
        index_by_id.setdefault(f.id, f)
    for requested in args.write_baseline:
        f = index_by_id.get(requested)
        if f is None:
            unknown.append(requested)
        else:
            selected.append(f)
    if unknown:
        print(
            "aios-audit: error: no current finding matches ID(s): " + ", ".join(unknown),
            file=sys.stderr,
        )
        print("Baselining is only possible for findings present in the current audit.", file=sys.stderr)
        return EXIT_USAGE

    baseline_file = Path(args.baseline) if args.baseline else default_baseline_path(repo)
    if not baseline_file.is_absolute() and str(baseline_file) == DEFAULT_BASELINE_RELPATH:
        baseline_file = default_baseline_path(repo)
    loaded = load_baseline(baseline_file)
    if not loaded.valid:
        for err in loaded.errors:
            print(f"aios-audit: baseline error: {err}", file=sys.stderr)
        print("Refusing to modify an invalid baseline (fail closed).", file=sys.stderr)
        return EXIT_BASELINE_INVALID

    new_entries = [
        entry_from_finding(
            f,
            rationale=args.rationale,
            owner=args.owner,
            created=date.today().isoformat(),
            review_days=args.review_days,
            scope=args.scope,
        )
        for f in selected
    ]
    merged = loaded.entries + new_entries
    save_baseline(baseline_file, merged)
    print(f"Wrote {len(new_entries)} baseline entr(y/ies) to {baseline_file}")
    for entry in new_entries:
        print(f"  {entry.id}  [{entry.rule}] {entry.path}  (scope={entry.scope}, review by {entry.review_date})")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
