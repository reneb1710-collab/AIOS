"""Check registry bootstrap: importing modules registers their checks."""

from . import (  # noqa: F401
    baseline_impl,
    effective_state,
    git_state,
    gov_status,
    identifiers,
    markdown_checks,
    orphans,
    references,
    register as register_module,
    reviews,
    tooling,
)

from .base import Check, all_checks, finding, register  # noqa: F401
