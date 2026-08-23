"""Controlled finding baseline, waivers, and regression detection.

This module is tooling configuration machinery.  It creates no AIOS
governance authority and must not be cited as a governance record.

Evidence fingerprint algorithm
-----------------------------
For a finding F the fingerprint is::

    fingerprint(F) = "fp" + sha1( join("|", parts) )[:16]

where ``parts`` are, in order:

1. ``rule``            — stripped, uppercased rule code (e.g. ``REF-MISS``)
2. ``path``            — repository-relative path with backslashes mapped to
                         forward slashes and lowercased (cross-platform stable)
3. ``category``        — stripped, uppercased audit category
4. ``description``     — normalized text (see below)
5. ``evidence``        — normalized concatenation of evidence lines

Text normalization is: Unicode NFKC, casefold, strip each line, drop empty
lines, collapse all runs of whitespace to a single space, and join lines
with ``\\n``.  The finding's line number is deliberately EXCLUDED so that a
document growing above the finding does not change the fingerprint; any
word-level change of the underlying condition DOES change it.

Comparison semantics
--------------------
Given current findings and a validated baseline:

- EXPIRED    an ACTIVE entry whose review date has passed; it no longer
             suppresses anything (fail closed) and its would-be matches
             surface as NEW.
- WAIVED     current finding matched by an ACTIVE entry in scope "fingerprint"
             or "path" (narrower than exact-ID matching; see below).
- EXISTING   current finding matched by an ACTIVE entry in scope "exact".
- CHANGED    current finding shares rule AND normalized path with an ACTIVE
             entry but has a different fingerprint: the condition drifted,
             so the old waiver no longer applies and the entry is STALE.
- REAPPEARED current finding matching (fingerprint OR rule+path) of a RETIRED
             entry — a previously resolved condition returned.
- NEW        everything else.
- RESOLVED   ACTIVE entry that matches no current finding by fingerprint nor
             by rule+path: the baselined condition appears fixed.
- STALE      entry whose rule was not observed anywhere in this audit run, or
             whose waiver target changed (see CHANGED).

Scopes (all narrow; directory-wide or severity-wide waiving is not
implemented):
- "exact"       entry ID must equal the current finding ID and fingerprints match
- "path"        rule + normalized path + fingerprint must match (tolerates ID drift)
- "fingerprint" fingerprint alone must match (tolerates document renames)

Matching priority per finding: exact > path > fingerprint.  A CHANGED
detection outranks a fingerprint-scope match only when the entry itself is
the drifted one; entries are never double-consumed except that one entry may
legitimately match several identical findings (duplicate conditions).
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Dict, List, Optional

from .model import Finding

DEFAULT_BASELINE_RELPATH = "tools/aios_audit/baseline.json"
BASELINE_FORMAT_VERSION = 1

VALID_STATUSES = ("ACTIVE", "RETIRED")
VALID_SCOPES = ("exact", "path", "fingerprint")
REQUIRED_FIELDS = (
    "id",
    "rule",
    "category",
    "severity",
    "confidence",
    "path",
    "fingerprint",
    "rationale",
    "owner",
    "created",
    "review_date",
    "status",
)


class BaselineError(RuntimeError):
    """Raised when a baseline file cannot be trusted (fail closed)."""


# --------------------------------------------------------------------------
# normalization / fingerprinting
# --------------------------------------------------------------------------

def normalize_path(path: str) -> str:
    """Cross-platform repository-relative path normalization."""
    return path.replace("\\", "/").strip().lower()


def normalize_text(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", text)
    lines = []
    for raw_line in normalized.splitlines():
        line = re.sub(r"\s+", " ", raw_line.strip())
        if line:
            lines.append(line)
    return "\n".join(lines).casefold()


def evidence_fingerprint(f: Finding) -> str:
    payload = "|".join(
        (
            f.rule.strip().upper(),
            normalize_path(f.file or ""),
            f.category.strip().upper(),
            normalize_text(f.description),
            normalize_text("\n".join(f.evidence)),
        )
    )
    return "fp" + hashlib.sha1(payload.encode("utf-8", "replace")).hexdigest()[:16]


# --------------------------------------------------------------------------
# model
# --------------------------------------------------------------------------

@dataclass
class BaselineEntry:
    id: str
    rule: str
    category: str
    severity: str
    confidence: str
    path: str
    fingerprint: str
    rationale: str
    owner: str
    created: str  # ISO date
    review_date: str  # ISO date; after this date the entry no longer suppresses
    status: str = "ACTIVE"  # ACTIVE | RETIRED
    scope: str = "exact"  # exact | path | fingerprint

    def is_expired(self, as_of: date) -> bool:
        if self.status != "ACTIVE":
            return False
        try:
            return date.fromisoformat(self.review_date) < as_of
        except ValueError:
            return True  # unparseable date fails closed

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "rule": self.rule,
            "category": self.category,
            "severity": self.severity,
            "confidence": self.confidence,
            "path": self.path,
            "fingerprint": self.fingerprint,
            "rationale": self.rationale,
            "owner": self.owner,
            "created": self.created,
            "review_date": self.review_date,
            "status": self.status,
            "scope": self.scope,
        }

    @classmethod
    def from_dict(cls, data) -> "BaselineEntry":
        if not isinstance(data, dict):
            raise BaselineError(f"baseline entry must be an object, got {type(data).__name__}")
        # 'path' may be an empty string for repository-level findings;
        # every other required field must be present and non-empty.
        missing = [
            key for key in REQUIRED_FIELDS
            if key not in data or data[key] is None or (data[key] == "" and key != "path")
        ]
        if missing:
            raise BaselineError(f"baseline entry missing required field(s): {', '.join(missing)}")
        extra_scope = data.get("scope", "exact")
        if extra_scope not in VALID_SCOPES:
            raise BaselineError(f"invalid scope {extra_scope!r}; valid: {', '.join(VALID_SCOPES)}")
        status = str(data["status"]).upper()
        if status not in VALID_STATUSES:
            raise BaselineError(f"invalid status {data['status']!r}; valid: {', '.join(VALID_STATUSES)}")
        for date_field in ("created", "review_date"):
            value = str(data[date_field])
            try:
                date.fromisoformat(value)
            except ValueError:
                raise BaselineError(
                    f"baseline entry has invalid {date_field} {value!r} (expected YYYY-MM-DD)"
                ) from None
        for sev_field in ("severity", "confidence"):
            if not isinstance(data[sev_field], str) or not data[sev_field].strip():
                raise BaselineError(f"baseline entry has invalid {sev_field}")
        return cls(
            id=str(data["id"]),
            rule=str(data["rule"]),
            category=str(data["category"]),
            severity=str(data["severity"]),
            confidence=str(data["confidence"]),
            path=normalize_path(str(data["path"])),
            fingerprint=str(data["fingerprint"]),
            rationale=str(data["rationale"]),
            owner=str(data["owner"]),
            created=str(data["created"]),
            review_date=str(data["review_date"]),
            status=status,
            scope=extra_scope,
        )


def entry_from_finding(
    f: Finding,
    *,
    rationale: str,
    owner: str,
    created: str,
    review_days: int,
    scope: str = "exact",
    status: str = "ACTIVE",
) -> BaselineEntry:
    return BaselineEntry(
        id=f.id,
        rule=f.rule,
        category=f.category,
        severity=f.severity.name,
        confidence=f.confidence.name,
        path=normalize_path(f.file or ""),
        fingerprint=evidence_fingerprint(f),
        rationale=rationale,
        owner=owner,
        created=created,
        review_date=(date.fromisoformat(created) + timedelta(days=review_days)).isoformat(),
        status=status,
        scope=scope,
    )


# --------------------------------------------------------------------------
# persistence (strict, fail-closed)
# --------------------------------------------------------------------------

@dataclass
class LoadedBaseline:
    entries: List[BaselineEntry] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    file: Optional[Path] = None

    @property
    def valid(self) -> bool:
        return not self.errors


def default_baseline_path(repo_root: Path) -> Path:
    return repo_root / DEFAULT_BASELINE_RELPATH


def load_baseline(path: Path) -> LoadedBaseline:
    loaded = LoadedBaseline(file=path)
    if not path.is_file():
        # Missing baseline is legitimate: an empty baseline, not an error.
        return loaded
    try:
        raw = path.read_bytes()
    except OSError as exc:
        loaded.errors.append(f"cannot read baseline file: {exc}")
        return loaded
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        loaded.errors.append("baseline file is not valid UTF-8")
        return loaded
    try:
        data = json.loads(text)
    except ValueError as exc:
        loaded.errors.append(f"baseline file is not valid JSON ({exc}); refusing to use it (fail closed)")
        return loaded
    if not isinstance(data, dict):
        loaded.errors.append("baseline file must contain a JSON object")
        return loaded
    version = data.get("version", BASELINE_FORMAT_VERSION)
    if version != BASELINE_FORMAT_VERSION:
        loaded.errors.append(f"unsupported baseline format version {version!r}")
        return loaded
    entries_raw = data.get("entries", [])
    if not isinstance(entries_raw, list):
        loaded.errors.append("'entries' must be a list")
        return loaded
    seen_ids: Dict[str, int] = {}
    for index, item in enumerate(entries_raw):
        try:
            entry = BaselineEntry.from_dict(item)
        except BaselineError as exc:
            loaded.errors.append(f"entries[{index}]: {exc}")
            continue
        if entry.id in seen_ids:
            loaded.errors.append(
                f"duplicate baseline entry id {entry.id!r} (entries[{seen_ids[entry.id]}] and entries[{index}])"
            )
            continue
        seen_ids[entry.id] = index
        loaded.entries.append(entry)
    return loaded


def save_baseline(path: Path, entries: List[BaselineEntry]) -> None:
    """Write the baseline atomically; creates parent directories."""
    deduped: Dict[str, BaselineEntry] = {}
    for entry in entries:
        deduped[entry.id] = entry  # later definitions win deterministically
    ordered = sorted(deduped.values(), key=lambda e: e.id)
    payload = {
        "version": BASELINE_FORMAT_VERSION,
        "tool": "aios-audit",
        "note": "Tooling configuration only; not an AIOS governance record.",
        "entries": [entry.to_dict() for entry in ordered],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


# --------------------------------------------------------------------------
# comparison engine
# --------------------------------------------------------------------------

NEW, EXISTING, WAIVED, CHANGED, RESOLVED, REAPPEARED, EXPIRED, STALE = (
    "NEW", "EXISTING", "WAIVED", "CHANGED", "RESOLVED", "REAPPEARED", "EXPIRED", "STALE",
)
COMPARISON_STATES = (NEW, EXISTING, WAIVED, CHANGED, RESOLVED, REAPPEARED, EXPIRED, STALE)


@dataclass
class FindingVerdict:
    finding_id: str
    state: str
    fingerprint: str
    matched_entry_id: Optional[str] = None
    detail: str = ""


@dataclass
class EntryVerdict:
    entry_id: str
    state: str
    detail: str = ""


@dataclass
class ComparisonResult:
    verdicts: List[FindingVerdict] = field(default_factory=list)
    entry_verdicts: List[EntryVerdict] = field(default_factory=list)
    expired_entries: List[str] = field(default_factory=list)
    stale_entries: List[str] = field(default_factory=list)
    resolved_entries: List[str] = field(default_factory=list)

    @property
    def counts(self) -> Dict[str, int]:
        counts = {state: 0 for state in COMPARISON_STATES}
        for v in self.verdicts:
            counts[v.state] += 1
        return counts

    def state_for(self, finding_id: str) -> Optional[str]:
        for v in self.verdicts:
            if v.finding_id == finding_id:
                return v.state
        return None

    def has_regressions(self) -> bool:
        # EXPIRED counts as a regression on purpose: an expired waiver must
        # resurface its finding loudly instead of fading into the background.
        return any(v.state in (NEW, CHANGED, REAPPEARED, EXPIRED) for v in self.verdicts)

    def to_dict(self) -> dict:
        return {
            "states": self.counts,
            "findings": [
                {
                    "id": v.finding_id,
                    "state": v.state,
                    "fingerprint": v.fingerprint,
                    "matched_entry": v.matched_entry_id,
                    "detail": v.detail,
                }
                for v in sorted(self.verdicts, key=lambda v: v.finding_id)
            ],
            "expired_waivers": list(self.expired_entries),
            "stale_entries": list(self.stale_entries),
            "resolved_entries": list(self.resolved_entries),
        }


_SCOPE_PRIORITY = {"exact": 0, "path": 1, "fingerprint": 2}


def compare_findings(
    findings: List[Finding],
    baseline: LoadedBaseline,
    *,
    observed_rules: set,
    as_of: date,
) -> ComparisonResult:
    result = ComparisonResult()
    active: List[BaselineEntry] = []
    retired: List[BaselineEntry] = []
    expired: List[BaselineEntry] = []
    for entry in baseline.entries:
        if entry.status == "ACTIVE" and entry.is_expired(as_of):
            expired.append(entry)
            result.expired_entries.append(entry.id)
            continue
        (retired if entry.status == "RETIRED" else active).append(entry)

    def scope_match(entry: BaselineEntry, fp: str, f_id: str, rule: str, norm_path: str) -> bool:
        if entry.fingerprint != fp:
            return False
        if entry.scope == "exact":
            return entry.id == f_id
        if entry.scope == "path":
            return entry.rule == rule and entry.path == norm_path
        return True  # scope "fingerprint"

    def best_match(pool, fp: str, f_id: str, rule: str, norm_path: str):
        candidates = [e for e in pool if scope_match(e, fp, f_id, rule, norm_path)]
        if not candidates:
            return None
        candidates.sort(key=lambda e: (_SCOPE_PRIORITY[e.scope], e.id))
        return candidates[0]

    satisfied_entries: set = set()

    for f in findings:
        fp = evidence_fingerprint(f)
        norm_file = normalize_path(f.file or "")

        # 1. Expired waivers never suppress (fail closed); surface as EXPIRED.
        expired_match = best_match(expired, fp, f.id, f.rule, norm_file)
        if expired_match is not None:
            result.verdicts.append(
                FindingVerdict(
                    f.id,
                    EXPIRED,
                    fp,
                    expired_match.id,
                    f"waiver expired on {expired_match.review_date}; the finding is active again",
                )
            )
            continue

        # 2. Active baseline / waiver match.
        match = best_match(active, fp, f.id, f.rule, norm_file)
        if match is not None:
            satisfied_entries.add(match.id)
            if match.scope == "exact":
                result.verdicts.append(
                    FindingVerdict(f.id, EXISTING, fp, match.id, "matched by exact finding identity")
                )
            else:
                result.verdicts.append(
                    FindingVerdict(f.id, WAIVED, fp, match.id, f"waived via {match.scope}-scoped entry")
                )
            continue

        # 3. Drifted condition at a previously baselined location?
        drifted = [
            e
            for e in active
            if e.rule == f.rule and e.path == norm_file and e.id not in satisfied_entries
        ]
        if drifted:
            entry = sorted(drifted, key=lambda e: e.id)[0]
            result.stale_entries.append(entry.id)
            result.verdicts.append(
                FindingVerdict(
                    f.id,
                    CHANGED,
                    fp,
                    entry.id,
                    "same rule and path were baselined but the evidence fingerprint changed",
                )
            )
            continue

        # 4. Previously resolved condition returning?
        reappeared = [
            e
            for e in retired
            if e.fingerprint == fp or (e.rule == f.rule and e.path == norm_file)
        ]
        if reappeared:
            entry = sorted(reappeared, key=lambda e: e.id)[0]
            result.verdicts.append(
                FindingVerdict(f.id, REAPPEARED, fp, entry.id, "condition matches a RETIRED baseline entry")
            )
            continue

        result.verdicts.append(FindingVerdict(f.id, NEW, fp))

    # Entry-level states.
    matched_ids = {v.matched_entry_id for v in result.verdicts if v.matched_entry_id}
    changed_ids = {v.matched_entry_id for v in result.verdicts if v.state == CHANGED}
    for entry in active:
        if entry.id in matched_ids or entry.id in changed_ids:
            continue
        still_around = [
            f
            for f in findings
            if f.rule == entry.rule and normalize_path(f.file or "") == entry.path
        ]
        if still_around:
            continue  # already reported as CHANGED above
        if entry.rule not in observed_rules:
            result.stale_entries.append(entry.id)
            result.entry_verdicts.append(
                EntryVerdict(entry.id, STALE, f"rule {entry.rule!r} was not observed in this audit run")
            )
        else:
            result.resolved_entries.append(entry.id)
            result.entry_verdicts.append(
                EntryVerdict(entry.id, RESOLVED, "no current finding matches this entry")
            )

    result.expired_entries.sort()
    result.stale_entries = sorted(set(result.stale_entries))
    result.resolved_entries.sort()
    result.verdicts.sort(key=lambda v: v.finding_id)
    return result


__all__ = [
    "BaselineEntry",
    "BaselineError",
    "ComparisonResult",
    "FindingVerdict",
    "LoadedBaseline",
    "compare_findings",
    "default_baseline_path",
    "evidence_fingerprint",
    "entry_from_finding",
    "load_baseline",
    "normalize_path",
    "normalize_text",
    "save_baseline",
]
