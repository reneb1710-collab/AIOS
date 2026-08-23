"""Category 2 â€” identifier integrity.

Governed identifier families audited:

- AIOS-*            (documents, e.g. AIOS-0001, AIOS-GOV-CORE-000002)
- WP-*              (work packages)
- ADR-*             (architecture decision records)
- ARC-IN-*          (architecture intent records)
- G-*, M-*          (governance actions / milestones referenced by the matrix)
- REV-*             (reviews)
- BOOT-*            (bootstrap instruments)

A distinction is maintained between *definitions* (headings, filename slugs,
bold metadata labels, inventory tables) and *references* (any other
occurrence).  Only definitions make an identifier "known"; a reference to a
completely unknown identifier is reported with calibrated confidence so that
prose mentions are not automatically treated as defects.
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from ..model import Confidence, Severity
from .base import finding, register

AIOS_ID_RE = re.compile(r"\bAIOS(?:-[A-Z0-9]+)+\b(?=-[a-z]|$|[^A-Za-z0-9-])")
SIMPLE_FAMILIES = {
    "WP": re.compile(r"(?<![\w-])WP-\d{3}\b"),
    "ADR": re.compile(r"(?<![\w-])ADR-[A-Z0-9]+(?:-[A-Z0-9]+)*\b"),
    "ARC-IN": re.compile(r"(?<![\w-])ARC-IN-\d+\b"),
    "G": re.compile(r"(?<![\w-])G-\d{2}\b"),
    "M": re.compile(r"(?<![\w-])M-\d{2}\b"),
    "REV": re.compile(r"(?<![\w-])REV-\d{3}\b"),
    "BOOT": re.compile(r"(?<![\w-])BOOT-\d{4}\b"),
}

# Malformed / inconsistent variants (deliberately narrower than the valid forms)
MALFORMED_RES = [
    ("WP short form", re.compile(r"(?<![\w-])WP-\d{1,2}\b")),
    ("unhyphenated WP form", re.compile(r"(?<![\w-])WP(?!\-)\d{3}\b")),
    (
        "lowercase identifier",
        re.compile(r"(?<![\w-])(?:wp|adr|rev|boot)-\d+\b", re.IGNORECASE),
    ),
    ("double hyphen", re.compile(r"\bAIOS-[A-Z0-9]+(?:--+[A-Z0-9]+)+\b")),
    ("trailing hyphen", re.compile(r"\bAIOS-[A-Z0-9]+(?:-[A-Z0-9]+)*-(?!\S)")),
]

GOVERNED_DIRS = ("docs/governance/", "docs/architecture/", "docs/reviews/", "docs/register/", "docs/operations/")


@dataclass
class Occurrence:
    identifier: str
    file: str
    line: int
    kind: str  # "definition" or "reference"
    context: str  # e.g. "heading", "filename", "metadata", "table", "prose"


@dataclass
class IdentifierIndex:
    occurrences: Dict[str, List[Occurrence]] = field(default_factory=lambda: defaultdict(list))

    def add(self, occ: Occurrence) -> None:
        self.occurrences[occ.identifier].append(occ)

    def defined_anywhere(self, identifier: str) -> bool:
        return any(is_definition(o.kind) for o in self.occurrences.get(identifier, ()))


DEFINITION_KINDS = {"heading", "metadata-id", "table", "filename"}
STRONG_DEFINITION_CONTEXTS = {"heading", "metadata-id", "filename"}


def is_definition(kind: str) -> bool:
    return kind in DEFINITION_KINDS


def _filename_identifier(rel_path: str) -> Optional[str]:
    """Derive a governed identifier from a filename slug like AIOS-0001-constitution.md."""
    name = rel_path.rsplit("/", 1)[-1]
    m = re.match(r"^(AIOS-[A-Z0-9]+(?:-[A-Z0-9]+)*?)(?:-[a-z0-9-]+)?\.md$", name)
    if m:
        candidate = m.group(1)
        # Trim slug words that are lowercase in the filename but got captured as
        # uppercase segments is impossible; but trim trailing numeric-less parts
        # such as "AIOS-0001-constitution" handled by the non-greedy group above.
        return candidate
    return None


def _definition_kind(heading_lines: set, line_no: int, line_text: str) -> Optional[str]:
    if line_no in heading_lines:
        return "heading"
    stripped = line_text.strip()
    if stripped.startswith("**") and ":" in stripped:
        label = stripped.split(":", 1)[0]
        # Only explicit identifier-allocation metadata defines ownership;
        # other bold fields (**Decision:** AIOS-REV-0002 ...) are references.
        return "metadata-id" if "identifier" in label.lower() else None
    if stripped.startswith("|"):
        return "table"
    return None


def build_identifier_index(ctx) -> IdentifierIndex:
    index = IdentifierIndex()
    for doc in ctx.docs:
        fid = _filename_identifier(doc.rel_path)
        if fid and doc.rel_path.startswith(GOVERNED_DIRS):
            index.add(Occurrence(fid, doc.rel_path, 1, "definition", "filename"))
        # O(1) heading lookup; scanning doc.headings per line made this check
        # quadratic on large documents.
        heading_lines = {h.line for h in doc.headings}
        in_fence = False
        for line_no, line in enumerate(doc.lines, start=1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            kind = _definition_kind(heading_lines, line_no, line)
            matches: List[Tuple[str, str]] = []
            m = AIOS_ID_RE.search(line)
            if m:
                matches.append(("AIOS", m.group(0)))
            for family, rx in SIMPLE_FAMILIES.items():
                for fm in rx.finditer(line):
                    matches.append((family, fm.group(0)))
            if not matches and kind is None:
                continue
            # Record every matched identifier; definitions use the line's context kind.
            for family, token in matches:
                index.add(
                    Occurrence(
                        token,
                        doc.rel_path,
                        line_no,
                        kind or "reference",
                        kind or "prose",
                    )
                )
    return index


@register("identifiers", "IDENTIFIER")
def check_identifiers(ctx) -> list:
    findings: List[dict] = []
    index = build_identifier_index(ctx)
    ctx._identifier_index = index  # reused by other checks (reviews, orphans)

    # 1. Duplicate definitions in different files.
    definitions: Dict[str, set] = defaultdict(set)
    definition_occurrences: Dict[str, List[Occurrence]] = defaultdict(list)
    for ident, occs in index.occurrences.items():
        for occ in occs:
            if is_definition(occ.kind):
                definitions[ident].add(occ.file)
                definition_occurrences[ident].append(occ)
    for ident, files in sorted(definitions.items()):
        if len(files) > 1:
            occs = definition_occurrences[ident]
            # Restatements of shared vocabulary (e.g. governance-action tables
            # quoted in many records) are normal; only strong definition
            # contexts (headings, metadata, filenames) imply ownership.
            strong = [o for o in occs if o.context in STRONG_DEFINITION_CONTEXTS]
            restatement_only = len(strong) < 2
            findings.append(
                finding(
                    "ID-DUP",
                    "IDENTIFIER",
                    Severity.INFO if restatement_only else Severity.MEDIUM,
                    Confidence.LOW if restatement_only else Confidence.MEDIUM,
                    (
                        f"Identifier {ident} appears in {len(files)} different documents"
                        + (" (restatement; no conflicting ownership implied)." if restatement_only else ".")
                    ),
                    file=sorted(files)[0],
                    line=next(o.line for o in occs if o.file == sorted(files)[0]),
                    evidence=tuple(f"{o.file}:{o.line} ({o.context})" for o in occs[:6]),
                    related_files=tuple(sorted(files)[1:]),
                    suggestion="Confirm which document owns the canonical definition; aliases should be recorded in the Register.",
                )
            )

    # 2. References to identifiers that are never defined anywhere.
    for ident, occs in sorted(index.occurrences.items()):
        if index.defined_anywhere(ident):
            continue
        refs = [o for o in occs if o.kind == "reference"]
        if not refs:
            continue
        # A "known" identifier mentioned only once in prose is a low-confidence
        # observation; many mentions without any definition raise confidence.
        conf = Confidence.LOW if len(refs) <= 2 else Confidence.MEDIUM
        first = refs[0]
        findings.append(
            finding(
                "ID-MISS",
                "IDENTIFIER",
                Severity.LOW,
                conf,
                f"Identifier {ident} is referenced but has no definition in any governed document.",
                file=first.file,
                line=first.line,
                evidence=tuple(f"{o.file}:{o.line}" for o in refs[:6]),
                related_files=tuple(sorted({o.file for o in refs[1:] if o.file != first.file})[:4]),
                suggestion="Verify whether a defining record exists elsewhere or whether the reference is dangling.",
            )
        )

    # 3. Malformed identifiers.
    for doc in ctx.docs:
        in_fence = False
        for line_no, line in enumerate(doc.lines, start=1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for label, rx in MALFORMED_RES:
                for m in rx.finditer(line):
                    token = m.group(0)
                    if label == "lowercase identifier" and token.islower() is False:
                        continue
                    findings.append(
                        finding(
                            "ID-BAD",
                            "IDENTIFIER",
                            Severity.LOW,
                            Confidence.MEDIUM,
                            f"Malformed identifier {token!r} ({label}).",
                            file=doc.rel_path,
                            line=line_no,
                            evidence=[line.strip()[:160]],
                        )
                    )

    # 4. Same identifier used in incompatible document-class contexts.
    # Only strong ownership contexts count; tables often merely restate.
    class_by_ident: Dict[str, set] = defaultdict(set)
    for ident, occs in index.occurrences.items():
        for occ in occs:
            if occ.context in STRONG_DEFINITION_CONTEXTS and ident.startswith("AIOS-"):
                class_by_ident[ident].add(_document_class(occ.file))
    for ident, classes in sorted(class_by_ident.items()):
        if len(classes) > 1:
            occs = [
                o
                for o in index.occurrences[ident]
                if o.context in STRONG_DEFINITION_CONTEXTS
            ]
            findings.append(
                finding(
                    "ID-CTX",
                    "IDENTIFIER",
                    Severity.MEDIUM,
                    Confidence.MEDIUM,
                    f"Identifier {ident} is defined in incompatible document contexts: {', '.join(sorted(classes))}.",
                    file=occs[0].file,
                    line=occs[0].line,
                    evidence=tuple(f"{o.file}:{o.line}" for o in occs[:6]),
                )
            )

    return findings


def _document_class(rel_path: str) -> str:
    if rel_path.startswith("docs/reviews/"):
        return "review record"
    if rel_path.startswith("docs/governance/"):
        return "governance record"
    if rel_path.startswith("docs/architecture/"):
        return "architecture record"
    if rel_path.startswith("docs/operations/"):
        return "programme record"
    if rel_path.startswith("docs/register/"):
        return "register record"
    if rel_path.startswith("releases/"):
        return "release record"
    return "other"
