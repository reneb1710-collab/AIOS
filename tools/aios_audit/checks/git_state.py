"""Category 1 — Git state checks (read-only)."""

from __future__ import annotations

from ..model import Confidence, Severity
from .base import finding, register


@register("git-state", "GIT")
def check_git_state(ctx) -> list:
    findings = []
    git = ctx.git
    if git is None:
        findings.append(
            finding(
                "GIT-000",
                "GIT",
                Severity.INFO,
                Confidence.HIGH,
                "Git state was not collected; git checks were skipped.",
                suggestion="Verify that git is installed and the target path is a repository.",
            )
        )
        return findings

    if not git.available:
        findings.append(
            finding(
                "GIT-000",
                "GIT",
                Severity.INFO,
                Confidence.MEDIUM,
                f"Git checks skipped: {git.error or 'git unavailable'}.",
                evidence=[git.error] if git.error else (),
            )
        )
        return findings
    if not git.is_repo:
        findings.append(
            finding(
                "GIT-001",
                "GIT",
                Severity.MEDIUM,
                Confidence.HIGH,
                "Target directory is not a Git repository.",
                evidence=[git.error or "git rev-parse reported no repository"],
            )
        )
        return findings

    if git.detached:
        findings.append(
            finding(
                "GIT-002",
                "GIT",
                Severity.MEDIUM,
                Confidence.HIGH,
                "Repository is in detached-HEAD state.",
                file=None,
                evidence=[f"HEAD commit: {git.head_commit}"] if git.head_commit else (),
                suggestion="Confirm whether a branch checkout was intended.",
            )
        )
    elif git.branch:
        findings.append(
            finding(
                "GIT-003",
                "GIT",
                Severity.INFO,
                Confidence.HIGH,
                f"Current branch: {git.branch}.",
                evidence=[f"HEAD commit: {git.head_commit}"] if git.head_commit else (),
            )
        )

    if git.dirty_files:
        findings.append(
            finding(
                "GIT-010",
                "GIT",
                Severity.HIGH if len(git.dirty_files) > 5 else Severity.MEDIUM,
                Confidence.HIGH,
                f"Working tree is dirty ({len(git.dirty_files)} changed tracked file(s)).",
                evidence=tuple(git.dirty_files[:20]),
                suggestion="Commit or stash changes before treating HEAD as a baseline.",
            )
        )

    if git.untracked_files:
        findings.append(
            finding(
                "GIT-011",
                "GIT",
                Severity.LOW,
                Confidence.HIGH,
                f"{len(git.untracked_files)} untracked file(s) present.",
                evidence=tuple(git.untracked_files[:20]),
            )
        )

    if git.has_upstream and git.upstream:
        if git.ahead or git.behind:
            findings.append(
                finding(
                    "GIT-020",
                    "GIT",
                    Severity.MEDIUM,
                    Confidence.HIGH,
                    f"Branch diverged from upstream {git.upstream} (ahead {git.ahead}, behind {git.behind}).",
                    evidence=[f"upstream: {git.upstream}", f"ahead={git.ahead}", f"behind={git.behind}"],
                )
            )
        else:
            findings.append(
                finding(
                    "GIT-021",
                    "GIT",
                    Severity.INFO,
                    Confidence.HIGH,
                    f"Branch is up to date with upstream {git.upstream}.",
                )
            )
    else:
        findings.append(
            finding(
                "GIT-022",
                "GIT",
                Severity.INFO,
                Confidence.HIGH,
                "No upstream/remote configured for the current branch; divergence check skipped.",
                suggestion="This is legitimate for local-only repositories.",
            )
        )

    return findings


@register("git-baseline", "BASELINE")
def check_baseline_tags(ctx) -> list:
    """Baseline/tag consistency is registered here to share git access."""
    from .baseline_impl import check_baseline_tags as impl

    return impl(ctx)


__all__ = []
