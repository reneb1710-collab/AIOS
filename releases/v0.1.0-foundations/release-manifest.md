# AIOS v0.1.0 Foundations — Release Manifest

**Status:** Draft  
**Release decision:** NOT READY  
**Release authority:** AIOS Technical Steering Committee  
**Source revision:** TBD — no release commit exists  
**Package scope:** AIOS engineering foundation documents and repository records

## Included assets

| Asset | Canonical path | State |
| --- | --- | --- |
| AIOS-0000 | docs/governance/AIOS-0000-operating-charter.md | Draft |
| AIOS-0000A | docs/architecture/AIOS-0000A-architecture-framework.md | Draft |
| AIOS-0001 | docs/governance/AIOS-0001-constitution.md | Draft |
| AIOS-0002 | docs/register/AIOS-0002-engineering-asset-register.md | Draft |
| AIOS-REV-0002 | docs/reviews/AIOS-REV-0002-release-readiness-assessment.md | Complete assessment; release decision NOT READY |
| AIOS-TSC-0001 | docs/governance/AIOS-TSC-0001-resolution-rev-0002.md | Official resolution; implementation pending |
| AIOS-REL-0001 | docs/architecture/AIOS-REL-0001-repository-information-architecture-release-packaging.md | Draft |

## Explicit exclusions

- production software;
- reference implementations;
- SDKs;
- validation or conformance tooling;
- CI/CD and GitHub Actions;
- a TSC release authorization;
- public support commitments; and
- a ratified v0.1.0 baseline.

This manifest is not evidence that the release is ready. It records the proposed package boundary.

## Manifest reconciliation status

This manifest is a draft control record and is not yet a complete file-level release manifest. The
current repository inventory is maintained in [current-inventory.md](../../docs/register/current-inventory.md).

The manifest must be reconciled against that inventory before release approval. In particular, the
release owner must make explicit decisions for root public-surface files, navigation views, review
records, register views, and the release-package control files themselves.

The source revision remains **TBD** because the repository has no initial commit. No GitHub Release,
release tag, or integrity claim may be created until the TSC changes the release decision and the
source revision is recorded.
