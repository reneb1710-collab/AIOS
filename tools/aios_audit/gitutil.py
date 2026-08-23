"""Safe, read-only Git access.

Every function tolerates: git not being installed, the target directory not
being a repository, and repositories without remotes or tags.  Failures are
returned as data (GitUnavailable / GitError), never raised past callers that
choose to degrade gracefully.
"""

from __future__ import annotations

import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional


class GitUnavailable(RuntimeError):
    pass


@dataclass
class GitInfo:
    available: bool = False
    is_repo: bool = False
    error: Optional[str] = None
    branch: Optional[str] = None
    detached: bool = False
    dirty_files: List[str] = field(default_factory=list)
    untracked_files: List[str] = field(default_factory=list)
    upstream: Optional[str] = None
    ahead: int = 0
    behind: int = 0
    has_upstream: bool = False
    head_commit: Optional[str] = None
    tags: Dict[str, str] = field(default_factory=dict)  # tag -> commit hash


def _run_git(repo: Path, *args: str) -> str:
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
        )
    except FileNotFoundError:
        raise GitUnavailable("git executable not found on PATH") from None
    except subprocess.TimeoutExpired:
        raise GitUnavailable(f"git {args[0]} timed out after 30s") from None
    if proc.returncode != 0:
        message = (proc.stderr or proc.stdout or "").strip().splitlines()
        detail = message[0] if message else f"exit code {proc.returncode}"
        raise GitError(f"git {args[0]} failed: {detail}")
    return proc.stdout


class GitError(RuntimeError):
    pass


def collect_git_info(repo: Path) -> GitInfo:
    """Collect repository state; degrades gracefully at every step."""
    info = GitInfo()
    try:
        _run_git(repo, "rev-parse", "--git-dir")
    except GitUnavailable as exc:
        info.error = str(exc)
        return info
    except GitError as exc:
        info.available = True
        info.error = f"not a git repository ({exc})"
        return info
    info.available = True
    info.is_repo = True

    try:
        branch = _run_git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip()
        if branch == "HEAD":
            info.detached = True
        else:
            info.branch = branch
    except (GitUnavailable, GitError) as exc:
        info.error = str(exc)

    try:
        info.head_commit = _run_git(repo, "rev-parse", "HEAD").strip()
    except (GitUnavailable, GitError):
        pass

    try:
        status = _run_git(
            repo,
            "-c",
            "core.quotepath=false",
            "status",
            "--porcelain",
            "--untracked-files=normal",
        )
    except (GitUnavailable, GitError) as exc:
        info.error = info.error or str(exc)
        status = ""
    for line in status.splitlines():
        if not line.strip():
            continue
        code, _, path = line.partition(" ")
        path = path.strip()
        if code == "??":
            info.untracked_files.append(path)
        elif code.startswith("?"):
            continue
        else:
            info.dirty_files.append(f"{code} {path}")

    try:
        upstream = _run_git(repo, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}").strip()
        info.has_upstream = True
        info.upstream = upstream
        counts = _run_git(repo, "rev-list", "--left-right", "--count", f"HEAD...{upstream}")
        # Parse defensively: unexpected output must degrade the divergence
        # check, never crash the audit (context build is not check-isolated).
        ahead_s, _, behind_s = counts.strip().partition("\t")
        try:
            info.ahead = int(ahead_s.strip() or 0)
            info.behind = int(behind_s.strip() or 0)
        except ValueError:
            info.ahead = 0
            info.behind = 0
            info.error = info.error or f"unparseable rev-list output: {counts.strip()[:80]!r}"
    except GitError:
        info.has_upstream = False  # no remote/upstream configured: legitimate state
    except GitUnavailable as exc:
        info.error = info.error or str(exc)

    try:
        out = _run_git(repo, "for-each-ref", "--format=%(refname:short)%09%(objectname)", "refs/tags")
        for line in out.splitlines():
            name, _, commit = line.partition("\t")
            if name:
                info.tags[name.strip()] = commit.strip()
    except (GitUnavailable, GitError) as exc:
        info.error = info.error or str(exc)

    return info


def commit_exists(repo: Path, sha: str) -> Optional[bool]:
    """True/False when determinable; None when git is unavailable."""
    if not sha or len(sha) < 7:
        return None
    try:
        _run_git(repo, "cat-file", "-e", f"{sha}^{{commit}}")
        return True
    except GitUnavailable:
        return None
    except GitError:
        return False


def resolve_tag(repo: Path, tag: str) -> Optional[str]:
    """Commit a tag points at (peeled); None when unknown/unavailable."""
    try:
        out = _run_git(repo, "rev-parse", "--verify", "--end-of-options", f"{tag}^{{commit}}")
        return out.strip() or None
    except (GitUnavailable, GitError):
        return None
