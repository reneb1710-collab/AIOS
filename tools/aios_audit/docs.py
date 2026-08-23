"""Document loading and Markdown parsing helpers.

All parsing is defensive: a malformed document must never raise out of the
loader.  Files that cannot be decoded are still represented (with a recorded
decode error) so downstream checks can report them instead of crashing.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Tuple


@dataclass
class Heading:
    level: int
    text: str
    line: int

    @property
    def anchor(self) -> str:
        return github_anchor(self.text)


@dataclass
class Link:
    text: str
    target: str
    anchor: Optional[str]
    line: int


@dataclass
class Doc:
    """One scanned repository document."""

    rel_path: str  # repo-relative, forward slashes
    abs_path: Path
    text: str = ""
    lines: List[str] = field(default_factory=list)
    headings: List[Heading] = field(default_factory=list)
    decode_error: bool = False


_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_MD_LINK_RE = re.compile(r"!?\[([^\]]*)\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\s*\)")


def github_anchor(text: str) -> str:
    """Approximate the GitHub heading-anchor algorithm deterministically."""
    cleaned = text.strip().lower()
    cleaned = re.sub(r"[^\w\s\u2014\u2013-]", "", cleaned, flags=re.UNICODE)
    cleaned = cleaned.replace("\u2014", "").replace("\u2013", "")
    cleaned = re.sub(r"\s+", "-", cleaned.strip())
    return cleaned


def _decode(raw: bytes) -> Tuple[str, bool]:
    try:
        # utf-8-sig handles both plain UTF-8 and UTF-8 with BOM; trying it
        # first prevents a stray U+FEFF from corrupting line 1 parsing
        # (e.g. headings on the first line of a BOM-marked file).
        return raw.decode("utf-8-sig"), False
    except UnicodeDecodeError:
        return raw.decode("latin-1"), True


def load_doc(root: Path, rel_path: str) -> Doc:
    """Load one document; never raises for readable filesystem errors."""
    abs_path = root / rel_path
    if not abs_path.is_file():
        return Doc(rel_path=rel_path, abs_path=Path(rel_path))
    try:
        raw = abs_path.read_bytes()
    except OSError:
        return Doc(rel_path=rel_path, abs_path=Path(rel_path))
    text, decode_error = _decode(raw)
    doc = Doc(
        rel_path=rel_path,
        abs_path=abs_path,
        text=text,
        lines=text.splitlines(),
        decode_error=decode_error,
    )
    doc.headings = extract_headings(doc.lines)
    return doc


def scan_documents(root: Path, extra_suffixes: Tuple[str, ...] = ()) -> List[Doc]:
    """Load all Markdown (and optional extra) documents under root.

    Skips VCS/generated directories (single shared SKIP_DIRS list so that
    document scanning and file enumeration cannot diverge).  Deterministic
    order.  Directory symlinks are not followed; unreadable files yield
    blank documents rather than errors.
    """
    suffixes = {".md", ".markdown"} | set(extra_suffixes)
    docs: List[Doc] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        if path.suffix.lower() not in suffixes:
            continue
        docs.append(load_doc(root, path.relative_to(root).as_posix()))
    return docs


def extract_headings(lines: List[str]) -> List[Heading]:
    headings: List[Heading] = []
    in_fence = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = _HEADING_RE.match(line)
        if m:
            headings.append(Heading(level=len(m.group(1)), text=m.group(2), line=idx))
    return headings


def find_links(doc: Doc) -> List[Link]:
    """Extract inline Markdown links; fenced code blocks are skipped."""
    links: List[Link] = []
    in_fence = False
    for idx, line in enumerate(doc.lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in _MD_LINK_RE.finditer(line):
            target = m.group(2)
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            from urllib.parse import unquote

            target = unquote(target)
            anchor = None
            if "#" in target:
                target, _, frag = target.partition("#")
                anchor = frag or None
            links.append(Link(text=m.group(1), target=target, anchor=anchor, line=idx))
    return links


_FIELD_RE = re.compile(r"^\s*\*\*(?P<label>[^*]+?):?\*\*\s*(?P<value>\S.*)$")

# Directories never scanned or enumerated (shared by docs scanning and
# AuditContext.all_files so the two views cannot diverge).
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".pytest_cache", "audit-output", "validation-output"}


@dataclass
class StatusField:
    label: str
    value: str
    line: int
    section: str


def extract_status_fields(doc: Doc) -> List[StatusField]:
    """Extract ``**Label:** value`` metadata fields with their nearest heading."""
    fields: List[StatusField] = []
    current_section = ""
    in_fence = False
    for idx, line in enumerate(doc.lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = _HEADING_RE.match(line)
        if m:
            current_section = m.group(2)
            continue
        fm = _FIELD_RE.match(line)
        if fm:
            fields.append(
                StatusField(
                    label=fm.group("label").strip(),
                    value=fm.group("value").strip().rstrip("*").strip(),
                    line=idx,
                    section=current_section,
                )
            )
    return fields


def suspicious_mojibake_spans(line: str) -> List[Tuple[int, int]]:
    """Locate classic UTF-8-misdecoded-as-Latin1 artifacts."""
    spans = []
    for match in re.finditer(r"(?:Ã.|Â[\s\S]?|â€.|ðŸ˜|\ufffd+)", line):
        spans.append(match.span())
    return spans
