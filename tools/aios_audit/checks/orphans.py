"""Category 10 — orphan detection.

Orphans are reported as observations with calibrated severity/confidence,
never as automatic defects.
"""

from __future__ import annotations

from pathlib import PurePosixPath
from typing import Dict, List, Set

from ..docs import find_links
from ..model import Confidence, Severity
from .base import finding, register
from .identifiers import _filename_identifier
from .register import GOVERNED_PREFIXES

INDEX_DOCS = ("docs/index/README.md", "docs/README.md")


def _resolve_link(doc_rel: str, target: str) -> str:
    if target.startswith(("#", "http://", "https://", "mailto:")):
        return ""
    normalized = target.split("#", 1)[0].replace("\\", "/")
    if not normalized:
        return ""
    base_dir = PurePosixPath(doc_rel).parent
    resolved = str(PurePosixPath(base_dir, normalized))
    parts = []
    for part in PurePosixPath(resolved).parts:
        if part == ".":
            continue
        if part == "..":
            if parts:
                parts.pop()
        else:
            parts.append(part)
    out = "/".join(parts)
    return out


@register("orphans", "ORPHAN")
def check_orphans(ctx) -> list:
    findings: List[dict] = []
    inbound: Dict[str, Set[str]] = {path: set() for path in ctx.all_files}

    for doc in ctx.docs:
        for link in find_links(doc):
            resolved = _resolve_link(doc.rel_path, link.target)
            if resolved in inbound and doc.rel_path != resolved:
                inbound[resolved].add(doc.rel_path)

    # Identifier mentions also count as references between records.
    index = getattr(ctx, "_identifier_index", None)
    if index is not None:
        file_for_ident: Dict[str, List[str]] = {}
        for path in ctx.all_files:
            fid = _filename_identifier(path)
            if fid:
                file_for_ident.setdefault(fid, []).append(path)
        for ident, occs in index.occurrences.items():
            targets = file_for_ident.get(ident, [])
            for target in targets:
                for occ in occs:
                    if occ.file != target:
                        inbound.setdefault(target, set()).add(occ.file)

    # Governed content files without any inbound reference.
    for path in sorted(inbound):
        if not path.startswith(GOVERNED_PREFIXES):
            continue
        if path.endswith("/README.md") or path == "README.md":
            continue  # navigation views are entry points by design
        if not path.endswith(".md"):
            continue
        if not inbound[path]:
            findings.append(
                finding(
                    "ORPH-GOV",
                    "ORPHAN",
                    Severity.LOW,
                    Confidence.MEDIUM,
                    f"Governed file is not referenced by any other document: {path}",
                    file=path,
                    suggestion="Orphans are observations, not defects; confirm the record belongs in the traceability graph.",
                )
            )

    # Registered governed assets absent from expected index documents.
    index_texts = {}
    for idx_path in INDEX_DOCS:
        doc = ctx.doc_by_path(idx_path)
        if doc is not None:
            index_texts[idx_path] = doc.text

    register_path = ctx.config.get("register_document", "docs/register/current-inventory.md")
    register_doc = ctx.doc_by_path(register_path)
    if register_doc is not None and index_texts:
        from .register import extract_registered_paths

        registered_paths = {p for p, _ in extract_registered_paths(ctx, register_doc)}
        for path in sorted(registered_paths):
            if path.startswith(GOVERNED_PREFIXES) and path.endswith(".md"):
                name_part = path.rsplit("/", 1)[-1]
                mentioned = any(name_part in text for text in index_texts.values())
                if not mentioned:
                    findings.append(
                        finding(
                            "ORPH-NO-INDEX",
                            "ORPHAN",
                            Severity.INFO,
                            Confidence.LOW,
                            f"Registered asset {path} does not appear in any repository index view.",
                            file=path,
                            evidence=[f"checked: {', '.join(index_texts)}"],
                        )
                    )
    return findings


__all__ = ["check_orphans"]
