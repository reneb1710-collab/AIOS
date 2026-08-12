# AIOS Releases

This directory contains release manifests, notes, readiness records, compatibility statements, support boundaries, integrity records, and controlled withdrawal or correction records.

Release records are subordinate to the Asset Register, applicable reviews, and formal governance decisions.

## Current release target

[AIOS v0.1.0 Foundations](v0.1.0-foundations/README.md) is a draft release package. It is **NOT READY** for public architectural baseline status.

The controlling records are:

- [AIOS-REV-0002 Release Readiness Review](../docs/reviews/AIOS-REV-0002-release-readiness-assessment.md)
- [AIOS-TSC-0001 Resolution](../docs/governance/AIOS-TSC-0001-resolution-rev-0002.md)

Repository licensing is recorded in the root [LICENSE](../LICENSE) and [NOTICE](../NOTICE) files. Licensing does not change the current **NOT READY** release decision.

A GitHub Release must not be created until the TSC changes the release decision and the package contains the required evidence.

## Package reconciliation status

The current package is intentionally a draft. Its manifest is not yet a complete projection of the
repository inventory: root controls, navigation views, the provisional inventory, and some review
records require explicit inclusion or exclusion decisions.

Before a GitHub Release is created, the package must identify:

- every included registered asset and exact version;
- every excluded asset and the reason for exclusion;
- the immutable source commit and release tag;
- integrity evidence for the package;
- license status;
- release owner and approving authority; and
- the final TSC decision.

The [provisional inventory](../docs/register/current-inventory.md) is the current reconciliation
input. It does not change the package status from **NOT READY**.
