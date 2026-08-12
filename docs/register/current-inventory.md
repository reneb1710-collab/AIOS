# AIOS Current Repository Inventory

**Inventory status:** Controlled RR-001 registration view; repository-wide registration remains incomplete  
**Snapshot date:** 2026-08-09  
**Controlling specification:** [AIOS-0002 Engineering Asset Register](AIOS-0002-engineering-asset-register.md)  
**Release target:** AIOS v0.1.0 Foundations  
**Authority status:** AIOS-0002 remains a draft control document; this snapshot does not change that status.
**Normative status:** Register metadata view; subordinate to AIOS-0002  
**Lifecycle state:** Registered view / In Progress / Future / v0.1.0 not ready  
**Owning role:** Records and Asset Register Custodian  
**Reviewing role:** Independent Review Authority  
**Records custodian:** Records and Asset Register Custodian  
**Approval authority:** Records and Asset Register Custodian for metadata registration; Technical Steering Committee for baseline disposition  
**Dependencies:** AIOS-0002; AIOS-GOV-CORE-000003; AIOS-GOV-CORE-000001; AIOS-GOV-CORE-000002; AIOS-GOV-CORE-000004  
**Traceability:** RR-001; WP-001; WP-002; first Git baseline package

## Purpose

This document records the repository contents observed during the hardening pass and RR-001 before
the first initial commit. It is a controlled register view that records the completed WP-001/WP-002
metadata registrations while repository-wide registration remains open.

It is intentionally not presented as a completed authoritative Register. Required ownership,
typed identifier allocation, review evidence, release membership, and relationship metadata remain
unresolved where the repository does not contain evidence for them.

## Registration rules applied

- Existing foundational identifiers and filenames are preserved.
- Existing non-canonical names are treated as historical aliases until the Register Custodian allocates or confirms typed identifiers.
- `Pending allocation` means that no identifier is invented by this snapshot.
- `Unassigned` means that no accountable owner is evidenced by the current repository.
- `Draft` and `NOT READY` states are retained; this inventory does not approve or release assets.
- Repository controls and navigation files are included because they affect publication, contribution, or traceability.
- This file is explicitly classified as a controlled register view; repository-wide registration remains required before the first public release.

## Current inventory summary

| Inventory group | Count | Current condition | Required follow-up |
|---|---:|---|---|
| Root controls and public surface | 12 | Present; security and activation controls remain incomplete. | Assign owners; resolve remaining public-operation decisions. |
| GitHub-local configuration | 3 | Navigation and pull-request guidance present; ownership and issue controls are not active. | Add verified ownership and community configuration when contribution intake is approved. |
| Documentation navigation views | 14 | Family landing pages present. | Register views and materialize required category indexes. |
| Canonical engineering records | 15 | Foundational records, WP-001/WP-002 assets, programme control, and reviews present; several remain drafts or historical snapshots. | Reconcile remaining aliases, status, owners, and relationships. |
| Register data view | 1 | This provisional inventory is present but not yet authoritative. | Promote or replace it with an approved Register record set. |
| Release records | 8 | v0.1.0 package present as a draft and explicitly NOT READY. | Reconcile package membership and add immutable source evidence after a commit exists. |
| Templates, examples, and assets navigation | 10 | Reserved navigation and template surfaces present. | Register active templates and retain future directories only when governed assets exist. |
| **Total files in snapshot** | **63** | **Controlled working baseline including this register view and the licensing package** | **Complete repository-wide registration and convert the view into an authoritative Register record set.** |

## Complete path inventory

### Root controls and public surface

- `.editorconfig` — repository standard; identifier pending allocation; owner unassigned.
- `.gitattributes` — repository standard; identifier pending allocation; owner unassigned.
- `.gitignore` — repository standard; identifier pending allocation; owner unassigned.
- `CHANGELOG.md` — release-history surface; identifier pending allocation; Draft; NOT READY.
- `CODE_OF_CONDUCT.md` — governance surface; identifier pending allocation; Draft; inactive until enforcement is configured.
- `CONTRIBUTING.md` — contributor governance surface; identifier pending allocation; Draft; inactive until contribution intake is approved.
- `GOVERNANCE.md` — governance navigation pointer; identifier pending allocation; Draft; subordinate to canonical governance records.
- `LICENSE` — repository license; identifier pending allocation; Apache License 2.0.
- `NOTICE` — project attribution notice; identifier pending allocation; Apache License 2.0 companion file.
- `README.md` — public project orientation; identifier pending allocation; Draft; NOT READY.
- `SECURITY.md` — security guidance; identifier pending allocation; Draft; private reporting path not active.
- `SUPPORT.md` — support boundary; identifier pending allocation; Draft; no support commitment.

### GitHub-local configuration

- `.github/README.md` — GitHub configuration navigation; identifier pending allocation; Draft.
- `.github/ISSUE_TEMPLATE/README.md` — issue-template reservation; identifier pending allocation; Future/inactive.
- `.github/PULL_REQUEST_TEMPLATE.md` — pull-request quality checklist; identifier pending allocation; Draft; does not activate contribution intake.

### Documentation navigation views

- `docs/README.md`
- `docs/architecture/README.md`
- `docs/archive/README.md`
- `docs/decisions/README.md`
- `docs/governance/README.md`
- `docs/index/README.md`
- `docs/operations/README.md`
- `docs/reference/README.md`
- `docs/register/README.md`
- `docs/requirements/README.md`
- `docs/research/README.md`
- `docs/reviews/README.md`
- `docs/roadmap/README.md`
- `docs/standards/README.md`

These navigation views are subordinate to AIOS-0002. Each requires a Register record or an explicit
classification as a generated or maintained view before release.

### Canonical engineering records

| Path | Existing identifier or alias | Best-fit class | Current state |
|---|---|---|---|
| `docs/governance/AIOS-0000-operating-charter.md` | AIOS-0000 | GOV | Draft; TSC review required |
| `docs/architecture/AIOS-0000A-architecture-framework.md` | AIOS-0000A | FWK | Draft; architectural review required |
| `docs/governance/AIOS-0001-constitution.md` | AIOS-0001 | CON | WP-001 Approved constitutional baseline; normative content frozen; source release status remains Draft; bootstrap execution not recorded |
| `docs/register/AIOS-0002-engineering-asset-register.md` | AIOS-0002 | FWK / REL control | v0.2.0 draft control specification; RR-001 registration appendix added; authority remains proposed |
| `docs/reviews/AIOS-0001-architecture-review.md` | AIOS-0001-architecture-review | REV | Historical review; typed identifier pending |
| `docs/reviews/AIOS-ARCH-0001-baseline-consolidation-review.md` | AIOS-ARCH-0001 | REV | Historical review; reconciliation required |
| `docs/reviews/AIOS-REV-0002-release-readiness-assessment.md` | AIOS-REV-0002 | REV | Official review; NOT READY |
| `docs/governance/AIOS-TSC-0001-resolution-rev-0002.md` | AIOS-TSC-0001 | GOV | Official resolution; implementation pending |
| `docs/architecture/AIOS-REL-0001-repository-information-architecture-release-packaging.md` | AIOS-REL-0001 | ARC / REL | Draft repository engineering specification |
| `docs/governance/AIOS-GOV-CORE-000001-authority-and-decision-matrix.md` | AIOS-GOV-CORE-000001 | GOV | Registered baseline asset; WP-002 approved for baseline control; non-effective; embedded Matrix metadata remains unchanged |
| `docs/governance/AIOS-GOV-CORE-000002-governance-authority-inventory.md` | AIOS-GOV-CORE-000002 | GOV | Registered; normative source for WP-002; non-effective |
| `docs/governance/AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md` | AIOS-GOV-CORE-000003 | GOV | Registered; Approved WP-001 baseline evidence; constitutional content frozen; not a bootstrap transition record |
| `docs/governance/AIOS-BOOT-0001-initial-constitutional-adoption-instrument.md` | AIOS-BOOT-0001 | GOV evidence | Registered; Draft; Not Effective; bootstrap not executed |
| `docs/governance/AIOS-GOV-CORE-000004-governance-baseline-freeze-record.md` | AIOS-GOV-CORE-000004 | GOV | Registered; ready for first non-release Git baseline; public release not authorized |
| `docs/operations/AIOS-PROGRAM-0001-foundations-delivery-plan.md` | AIOS-PROGRAM-0001 | OPS | Registered; WP-001 and WP-002 approved for baseline control; later work packages Not Started |

The existing names are retained for historical integrity. Typed identifier migration, if required,
must be allocated and approved through the Register process; this inventory does not silently rename
or reclassify them.

The registered baseline asset metadata and deferred-action ownership assignments are maintained in
[AIOS-0002 Appendix A](AIOS-0002-engineering-asset-register.md#appendix-a--rr-001-controlled-registration-record-set).
The Matrix and Constitution content remains unchanged under RR-001 scope constraints.

### Register data view

- `docs/register/current-inventory.md` — provisional inventory snapshot; identifier pending allocation;
  not authoritative until the required Register metadata and approval are complete.

### Release records

- `releases/README.md` — Release Index landing page; identifier pending allocation; Draft; NOT READY.
- `releases/v0.1.0-foundations/README.md` — package overview; identifier pending allocation; Draft; NOT READY.
- `releases/v0.1.0-foundations/compatibility.md` — compatibility boundary; identifier pending allocation; Draft.
- `releases/v0.1.0-foundations/integrity.md` — integrity record; identifier pending allocation; incomplete until a source revision exists.
- `releases/v0.1.0-foundations/release-manifest.md` — release manifest; identifier pending allocation; incomplete until reconciled with the inventory.
- `releases/v0.1.0-foundations/release-notes.md` — release notes; identifier pending allocation; Draft; NOT READY.
- `releases/v0.1.0-foundations/release-readiness.md` — release gate record; identifier pending allocation; all current gates not accepted.
- `releases/v0.1.0-foundations/support.md` — release support boundary; identifier pending allocation; Draft.

### Templates, examples, and assets navigation

- `templates/README.md`
- `templates/architecture/README.md`
- `templates/contributor/README.md`
- `templates/evidence/README.md`
- `templates/governance/README.md`
- `templates/releases/README.md`
- `templates/requirements/README.md`
- `templates/reviews/README.md`
- `examples/README.md`
- `assets/README.md`

These files establish reserved locations and purpose boundaries. They do not represent approved
templates, examples, or implementation assets.

## Open registration defects

The following defects remain intentionally visible:

1. No accountable person or team is assigned for the Register, release, architecture, security, or repository maintenance.
2. Several legacy identifiers do not follow the typed identifier form in AIOS-0002.
3. No complete relationship graph exists between the records.
4. Release membership is not reconciled with the complete file inventory.
5. No immutable source revision exists because the repository has no initial commit.
6. AIOS v0.1.0 Foundations remains NOT READY.

## Conversion gate

This provisional snapshot may be promoted to the authoritative Register only when the Register
Custodian, applicable owners, and the TSC have resolved the open defects or recorded explicit,
time-bound decisions. The snapshot is evidence of inventory coverage; it is not evidence of release
approval.
