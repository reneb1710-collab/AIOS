"""AuditContext: shared, read-only state passed to every check."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

from .docs import SKIP_DIRS, Doc, scan_documents
from .gitutil import GitInfo, collect_git_info


@dataclass
class AuditContext:
    root: Path
    docs: List[Doc] = field(default_factory=list)
    git: Optional[GitInfo] = None
    config: Dict = field(default_factory=dict)
    config_errors: List[str] = field(default_factory=list)

    @classmethod
    def build(cls, repo: Path) -> "AuditContext":
        ctx = cls(root=repo.resolve())
        ctx.docs = scan_documents(ctx.root)
        ctx.git = collect_git_info(ctx.root)
        ctx.config, ctx.config_errors = _load_config(ctx.root)
        return ctx

    def doc_by_path(self, rel_path: str) -> Optional[Doc]:
        rel = rel_path.replace("\\", "/")
        for doc in self.docs:
            if doc.rel_path == rel:
                return doc
        return None

    @property
    def all_files(self) -> List[str]:
        """All repository files (excluding SKIP_DIRS), forward slashes, sorted."""
        if getattr(self, "_all_files", None) is None:
            files = []
            for p in sorted(self.root.rglob("*")):
                if not p.is_file():
                    continue
                parts = p.relative_to(self.root).parts
                if any(part in SKIP_DIRS for part in parts):
                    continue
                files.append(p.relative_to(self.root).as_posix())
            self._all_files = files
        return self._all_files


def _load_config(root: Path) -> tuple:
    """Optional configuration: expected tags, protected paths, register path.

    A malformed configuration is returned as an error instead of being
    silently ignored: silently dropping expected_tags or a custom register
    path would produce misleading audit results.
    """
    candidate = root / "aios-audit.json"
    if not candidate.is_file():
        return {}, []
    try:
        data = json.loads(candidate.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return {}, [f"configuration file aios-audit.json could not be loaded: {exc}"]
    if not isinstance(data, dict):
        return {}, ["configuration file aios-audit.json must contain a JSON object"]
    return data, []
