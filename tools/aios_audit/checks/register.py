"""Category 4 — register / inventory consistency."""

from __future__ import annotations

import re
from collections import defaultdict
from pathlib import PurePosixPath
from typing import Dict, List, Set, Tuple

from ..model import Confidence, Severity
from .base import finding, register

DEFAULT_REGISTER_DOC = "docs/register/current-inventory.md"

# Backticked repository paths in list items and tables of the inventory.
_PATH_IN_BACKTICKS = re.compile(r"`([^`\n]+)`")

GOVERNED_PREFIXES = (
    "docs/governance/",
    "docs/architecture/",
    "docs/reviews/",
    "docs/operations/",
    "docs/register/",
    "releases/",
)

NAV_VIEW_NAMES = {"README.md"}


def _looks_like_repo_path(token: str) -> bool:
    if "\\" in token or token.startswith(("http", "~")):
        return False
    if any(sep in token for sep in "/"):
        parts = PurePosixPath(token).parts
        return ".." not in parts and not parts[0].startswith(("$", "{"))
    # root-level files like CHANGELOG.md or LICENSE
    return bool(re.match(r"^[A-Za-z0-9._-]+$", token)) and "." in token


def extract_registered_paths(ctx, register_doc) -> List[Tuple[str, int]]:
    """Return [(path, line)] entries recorded in the register document."""
    entries: List[Tuple[str, int]] = []
    in_fence = False
    for line_no, line in enumerate(register_doc.lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in _PATH_IN_BACKTICKS.finditer(line):
            token = m.group(1).strip()
            if not _looks_like_repo_path(token):
                continue
            entries.append((token.replace("\\", "/"), line_no))
    return entries


@register("register-consistency", "REGISTER")
def check_register(ctx) -> list:
    findings: List[dict] = []
    register_path = ctx.config.get("register_document", DEFAULT_REGISTER_DOC)
    register_doc = ctx.doc_by_path(register_path)
    if register_doc is None:
        findings.append(
            finding(
                "REG-000",
                "REGISTER",
                Severity.MEDIUM,
                Confidence.HIGH,
                f"Register document {register_path} was not found; register consistency could not be checked.",
                file=register_path,
            )
        )
        return findings

    registered = extract_registered_paths(ctx, register_doc)
    by_path: Dict[str, List[int]] = defaultdict(list)
    for path, line in registered:
        by_path[path].append(line)

    existing_files: Set[str] = set(ctx.all_files)

    # 1. Registered files that are missing from the working tree.
    for path, lines in sorted(by_path.items()):
        if path not in existing_files:
            evidence = [f"{register_path}:{ln}" for ln in lines[:3]]
            related = []
            base_name = path.rsplit("/", 1)[-1]
            if base_name:
                candidates = [p for p in existing_files if p.rsplit("/", 1)[-1] == base_name and p != path]
                related = candidates[:3]
            severity = Severity.MEDIUM if related else Severity.HIGH
            findings.append(
                finding(
                    "REG-MISS",
                    "REGISTER",
                    severity,
                    Confidence.HIGH,
                    f"Registered file is missing from the repository: {path}",
                    file=register_path,
                    line=lines[0],
                    evidence=tuple(evidence),
                    related_files=tuple(related),
                    suggestion="Update the registration to the current path, or restore the file.",
                )
            )

    # 2. Duplicate registrations.
    for path, lines in sorted(by_path.items()):
        if len(lines) > 1:
            findings.append(
                finding(
                    "REG-DUP",
                    "REGISTER",
                    Severity.MEDIUM,
                    Confidence.HIGH,
                    f"Path {path} is registered {len(lines)} times.",
                    file=register_path,
                    line=lines[0],
                    evidence=tuple(f"{register_path}:{ln}" for ln in lines[:5]),
                )
            )

    # 3. Governed files present but apparently unregistered.
    inventory_self = {register_path}
    for path in existing_files:
        if path == register_path or path in inventory_self:
            continue
        if not path.startswith(GOVERNED_PREFIXES):
            continue
        if path.endswith(".md") is False:
            continue
        if path not in by_path:
            findings.append(
                finding(
                    "REG-UNREG",
                    "REGISTER",
                    Severity.MEDIUM,
                    Confidence.MEDIUM,
                    f"Governed file present but absent from the inventory/register view: {path}",
                    file=path,
                    evidence=[f"{register_path} does not list this path"],
                    suggestion="Confirm whether the asset requires registration under AIOS-0002.",
                )
            )

    return findings


__all__ = ["check_register", "extract_registered_paths"]
