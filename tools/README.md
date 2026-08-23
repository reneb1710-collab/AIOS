# aios-audit — Repository Integrity Auditor (Engineering Tooling)

> **This is engineering tooling, not an AIOS governance record.**
> Running the auditor, editing `baseline.json`, or changing
> `aios-audit.json` creates no governance authority, approves nothing,
> and changes no AIOS lifecycle state. Findings are *observations about
> repository state*, produced deterministically from the working tree.

`aios-audit` inspects a repository and reports inconsistencies between its
Git state, files, Markdown documents, identifiers, registration records,
reviews, releases, and cross-references. It is strictly read-only with
respect to the audited repository; the only file it ever writes is the
baseline you explicitly ask it to write.

## Installation

Requirements: Python 3.9+ (3.13 verified; 3.10–3.12 exercised by CI).
No runtime dependencies.

```bash
# Option A — install (recommended; provides the `aios-audit` command)
pip install -e ".[dev]"     # from the repository root

# Option B — standalone, no installation (works because there are zero deps)
python tools/aios-audit.py --help

# Both forms are equivalent. The installed command:
aios-audit --repo PATH [options]
```

Development setup:

```bash
pip install -e ".[dev]"   # pytest + ruff
pytest                    # run the test suite (tests/)
ruff check tools tests    # lint
```

## Commands and exit codes

| Exit code | Meaning |
|---|---|
| `0` | success (findings may exist — findings are not failures) |
| `1` | regression: `--fail-on-new` detected NEW/CHANGED/REAPPEARED/EXPIRED, or `--fail-on LEVEL` threshold met |
| `2` | usage error (bad flag, unknown finding ID, missing repo path) |
| `3` | baseline failed validation — the audit result is not evaluated (fail closed) |

Common operations:

```bash
aios-audit --repo .                       # human-readable report
aios-audit --repo . --json                # machine-readable, deterministic
aios-audit --repo . --severity HIGH       # filter to HIGH and above
aios-audit --repo . --category REFERENCE  # one category only
aios-audit --list-categories              # GIT, IDENTIFIER, ..., TOOLING

# Baseline / regression workflow
aios-audit --repo . --json                          # 1. review findings
aios-audit --write-baseline <FINDING-ID> \
    --rationale "accepted condition: <reason>"      # 2. baseline explicitly
aios-audit --baseline                               # 3. compare against baseline
aios-audit --baseline --fail-on-new                 # 4. CI regression gate
```

There is deliberately **no bulk-baseline flag**. Every waived finding must be
selected by ID and carry a rationale.

## Output

Human output groups findings by severity; JSON output is stable across runs
on identical input (sort keys fixed; use `--as-of YYYY-MM-DD` when waiver
expiry dates could differ between runs). Each finding has: deterministic
`id` (`RULE-<sha1[:10]>`), `rule`, `category`, `severity`
(INFO/LOW/MEDIUM/HIGH/CRITICAL), `confidence`, `file`, `line`,
`description`, `evidence`, `related_files`, `suggestion`.

In baseline mode two extra sections appear (`"baseline"`, per-finding
comparison states); without `--baseline` the JSON schema is exactly the v1
contract above.

## Baseline and waiver semantics

Baseline file: `<repo>/tools/aios_audit/baseline.json` (override with
`--baseline FILE`; an explicitly named file that does not exist is a usage
error, while the default location missing simply means "empty baseline").

Each entry records: finding id, rule, severity/confidence at baseline time,
normalized path, evidence fingerprint, rationale, owner, created date,
review date, status (`ACTIVE`/`RETIRED`), scope.

**Expiry**: after `review_date` an entry no longer suppresses anything.
Resurfaced findings are reported as `EXPIRED` and count as regressions.
Expired entries should be re-reviewed, re-justified, and rewritten with a
new review date — or retired.

Comparison states: `NEW`, `EXISTING`, `WAIVED`, `CHANGED`, `RESOLVED`,
`REAPPEARED`, `EXPIRED`, `STALE`. Key rules:

- A finding that merely moves within a file keeps its waiver (line numbers
  are excluded from identity).
- Any word-level change of the underlying evidence invalidates the waiver
  (`CHANGED`) — waivers do not survive evidence drift.
- Renaming a document invalidates `path`-scoped waivers (the condition
  reappears as `NEW`); use `fingerprint` scope only for deliberate
  relocation tracking.
- A previously resolved condition returning is `REAPPEARED` (regression).

### Evidence fingerprint algorithm

```
fingerprint = "fp" + sha1( rule | norm(path) | category |
                           norm(description) | norm(evidence) )[:16]
norm(path) = backslashes→"/", lowercase        # cross-platform
norm(text) = NFKC → casefold → strip/collapse whitespace per line
```

Line numbers are intentionally excluded; wording changes are intentionally
included.

### Fail-closed guarantees

Malformed/truncated/non-UTF-8 baseline JSON, duplicate entry IDs, missing
required fields, bad dates/status/scope, or an explicitly missing baseline
file all abort evaluation with exit code `3`. An invalid baseline is never
silently ignored, and a broken waiver never suppresses a finding.

## Configuration

Optional file `<repo>/aios-audit.json`:

```json
{
  "expected_tags": ["v1.2.3"],
  "register_document": "docs/register/current-inventory.md"
}
```

A malformed configuration produces a `TOOL-CONFIG` finding instead of being
ignored. Again: this file tunes the auditor; it does not govern AIOS.

## Development workflow

- Layout: `tools/aios_audit/` (package), `tools/aios_audit/checks/` (one
  module per category; register via `@register("name", "CATEGORY")`),
  `tests/` (pytest).
- Adding a check: create a module under `checks/`, import it in
  `checks/__init__.py`, emit `Finding`s via the factory in `base.py`.
  Checks must never raise for malformed input — the orchestrator converts
  an escaping exception into a HIGH finding so one bad document can never
  crash the audit.
- Determinism rules: sort everything user-visible; never embed wall-clock
  time or dict-ordering in output; hash inputs are versioned by this doc.
- Run the suite twice after changes; results must be identical.

## Troubleshooting

| Symptom | Cause | Action |
|---|---|---|
| exit 3, "baseline failed validation" | corrupt/hand-edited baseline | fix JSON or regenerate entries; never ignore |
| everything is NEW after first baseline run | expected — unbaselined findings stay NEW | baseline accepted conditions explicitly |
| `EXPIRED` findings appear | waiver review date passed | re-review and rewrite entry |
| git checks skipped | git missing or target not a repo | informational GIT-000/GIT-001 finding explains |
| mojibake/encoding findings | real corruption in scanned docs | genuine defect; fix the document |

## Limitations

- Windows verified locally; Linux/macOS exercised via CI configuration but
  not on maintainer hardware (symlink tests skip where privilege is absent).
- GitHub renders `.github/README.md` links relative to the repo root;
  auditor flags them as broken from `.github/` — known platform ambiguity,
  see live-report notes.
- Identifier "definitions" are heuristic (headings/metadata/filename slugs);
  LOW-confidence observations may need human triage.
- Performance: ~60-file repos audit in ~2–3s; multi-thousand-file repos are
  supported but slower; single huge Markdown files are linear.
