# AIOS-GOV-CORE-000004 — Governance Baseline Freeze Record

**Asset identifier:** AIOS-GOV-CORE-000004  
**Asset class:** GOV  
**Asset subtype:** Governance Baseline Freeze Record  
**Domain:** CORE  
**Asset version:** 0.4.0  
**Document status:** Ready for first immutable Git baseline; not a release  
**Review state:** RR-001 ready; baseline confirmation pending  
**Release state:** Future  
**Registration status:** Registered  
**Baseline identifier:** AIOS-GIT-BASELINE-000001 *(recommended; not yet created)*  
**Preparation date:** 2026-08-08  
**Finalisation review date:** 2026-08-09  
**Normative status:** Controlled governance baseline evidence; non-normative and non-release-authorizing  
**Lifecycle state:** Registered / Prepared / Future / Baseline confirmation pending  
**Owning role:** Records and Asset Register Custodian  
**Reviewing role:** Independent Review Authority  
**Records custodian:** Records and Asset Register Custodian  
**Approval authority:** Technical Steering Committee for baseline control; not AIOS v0.1.0 release approval  
**Dependencies:** AIOS-GOV-CORE-000003; AIOS-GOV-CORE-000001; AIOS-GOV-CORE-000002; AIOS-PROGRAM-0001; AIOS-0002  
**Traceability:** WP-001; WP-002; AIOS-GOV-CORE-000003; AIOS-GOV-CORE-000001; AIOS-GOV-CORE-000002; AIOS-PROGRAM-0001  
**Canonical location:** docs/governance/AIOS-GOV-CORE-000004-governance-baseline-freeze-record.md  
**Repository state:** Local working tree; branch `main`; no Git commit exists  
**Integrity reference:** Pending first Git commit  
**Release limitation:** This record does not approve AIOS v0.1.0 Foundations for release.  

## 1. Purpose

This record prepares the approved WP-001 and WP-002 outputs for the first immutable Git baseline.
It defines the exact baseline scope, dependency set, versions, approval position, integrity state,
and post-baseline change-control boundary.

It is a controlled evidence record. It does not amend the Constitution, activate constitutional
governance, appoint authorities, approve AIOS v0.1.0 Foundations, or replace the Engineering Asset
Register, Programme, Reviews, or TSC resolutions.

## 2. Freeze disposition

WP-001 and WP-002 are treated as approved work-package outputs for baseline preparation:

- **WP-001:** Approved; constitutional baseline frozen by [AIOS-GOV-CORE-000003](AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md).
- **WP-002:** Approved following resolution of the Emergency Governance Boundary findings F-01 and F-02; the approved implementation is [AIOS-GOV-CORE-000001](AIOS-GOV-CORE-000001-authority-and-decision-matrix.md) v0.8.0 and its governing [AIOS-GOV-CORE-000002](AIOS-GOV-CORE-000002-governance-authority-inventory.md) v0.4.0.

This disposition is for baseline control. It does not make the Matrix or Inventory effective before
registration, constitutional bootstrap, appointment of applicable authorities, and the evidence
conditions defined by those assets.

The first Git baseline shall be an immutable repository snapshot, not a release declaration. The
AIOS v0.1.0 Foundations release remains **NOT READY**.

## 3. Approved asset list

### 3.1 Approved work-package baseline assets

| Asset | Version | Baseline disposition | Authority state |
|---|---:|---|---|
| [AIOS-0001 Constitution](AIOS-0001-constitution.md) | 0.1.0 | WP-001 approved and constitutionally frozen | Content frozen; bootstrap not executed |
| [AIOS-GOV-CORE-000003 Constitutional Baseline Freeze Record](AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md) | 0.1.0 | Approved WP-001 evidence | Does not activate constitutional governance |
| [AIOS-GOV-CORE-000002 Governance Authority Inventory](AIOS-GOV-CORE-000002-governance-authority-inventory.md) | 0.4.0 | WP-002 governing specification | Approved for WP-002 baseline; non-effective until registration and authority conditions exist |
| [AIOS-GOV-CORE-000001 Authority & Decision Matrix](AIOS-GOV-CORE-000001-authority-and-decision-matrix.md) | 0.8.0 | WP-002 approved implementation | Approved for WP-002 baseline; non-effective until registration and authority conditions exist |
| AIOS-GOV-CORE-000004 Governance Baseline Freeze Record | 0.4.0 | This baseline-preparation record with RR-001 readiness disposition | Registered; becomes evidence for the first immutable snapshot after confirmation |

### 3.2 Included reference and historical assets

The following assets are included as dependencies or historical evidence. Their inclusion does not
change their current review or release state:

- [AIOS-0000 Operating Charter](AIOS-0000-operating-charter.md)
- [AIOS-0000A Architecture Framework](../architecture/AIOS-0000A-architecture-framework.md)
- [AIOS-0002 Engineering Asset Register](../register/AIOS-0002-engineering-asset-register.md)
- [AIOS-BOOT-0001 Initial Constitutional Adoption Instrument](AIOS-BOOT-0001-initial-constitutional-adoption-instrument.md)
- [AIOS-REV-0002 Release Readiness Assessment](../reviews/AIOS-REV-0002-release-readiness-assessment.md)
- [AIOS-TSC-0001 Resolution](AIOS-TSC-0001-resolution-rev-0002.md)
- [AIOS-PROGRAM-0001 Foundations Delivery Plan](../operations/AIOS-PROGRAM-0001-foundations-delivery-plan.md)
- [Provisional Current Repository Inventory](../register/current-inventory.md)
- [AIOS Master Index](../index/README.md)

These assets remain subject to their recorded statuses. Historical reviews and TSC resolutions are
preserved as immutable historical records.

## 4. Version manifest

The manifest records the versions visible in the repository at preparation time. “Not declared”
means that the current asset does not expose a controlled version field; no version is invented by
this record.

| Asset | Repository version | Current recorded state | Baseline role |
|---|---|---|---|
| AIOS-0000 Operating Charter | Not declared | Draft for TSC Review | Orientation and operating philosophy |
| AIOS-0000A Architecture Framework | Draft 0.1 | Draft for Architectural Review | Engineering framework and gates |
| AIOS-0001 Constitution | 0.1.0 | Source status Draft; WP-001 content approved and frozen | Constitutional source |
| AIOS-0002 Engineering Asset Register | 0.2.0 | Draft for Release Architecture Review; RR-001 registration appendix added | Register and Master Index authority |
| AIOS-GOV-CORE-000001 Authority & Decision Matrix | 0.8.0 | WP-002 approved implementation; file remains non-effective pending conditions | Operational governance implementation |
| AIOS-GOV-CORE-000002 Governance Authority Inventory | 0.4.0 | WP-002 approved governing specification; file remains non-effective pending conditions | Normative governance action inventory |
| AIOS-GOV-CORE-000003 Constitutional Baseline Freeze Record | 0.1.0 | Approved WP-001 evidence | Constitutional freeze evidence |
| AIOS-GOV-CORE-000004 Governance Baseline Freeze Record | 0.4.0 | Prepared, finalised, registration-reconciled, and assessed ready for a non-release Git baseline | First Git baseline evidence |
| AIOS-BOOT-0001 Initial Constitutional Adoption Instrument | 0.1.0 | Draft; Not Effective | Bootstrap evidence location |
| AIOS-PROGRAM-0001 Foundations Delivery Plan | 0.1.0 | Programme In Progress; WP-001 and WP-002 approved for baseline control | Delivery control |
| AIOS-REV-0002 Release Readiness Assessment | Not declared | Complete assessment; NOT READY | Historical release evidence |
| AIOS-TSC-0001 Resolution | Not declared | Official resolution; historical implementation record | Governance decision history |
| README.md | Not declared | Draft public orientation | Repository entry point |

## 5. Dependency manifest

| Upstream asset | Downstream asset or consumer | Dependency type |
|---|---|---|
| AIOS-0001 Constitution | AIOS-GOV-CORE-000002 Inventory | Constitutional authority and action source |
| AIOS-0001 Constitution | AIOS-GOV-CORE-000001 Matrix | Authority, precedence, thresholds, and reserved powers |
| AIOS-0000A Architecture Framework | AIOS-GOV-CORE-000001 Matrix | Lifecycle, gates, review, conformance, and release semantics |
| AIOS-0002 Engineering Asset Register | Inventory, Matrix, and baseline record | Identity, ownership, lifecycle, relationships, and registration |
| AIOS-GOV-CORE-000002 Inventory | AIOS-GOV-CORE-000001 Matrix | Normative action inventory to implementation route |
| AIOS-GOV-CORE-000001 Matrix | WP-003 through WP-011 | Operational decision routing and control boundary |
| AIOS-GOV-CORE-000003 Freeze Record | Inventory, Matrix, and downstream work | Frozen WP-001 constitutional source boundary |
| AIOS-REV-0002 | AIOS-TSC-0001 | Independent release-readiness findings to TSC disposition |
| AIOS-TSC-0001 | WP-001, WP-002, and Programme | Approved governance direction and release conditions |
| AIOS-PROGRAM-0001 | WP-001 through WP-011 | Programme sequence, dependencies, and evidence ownership |
| AIOS-BOOT-0001 | WP-001, WP-009, and WP-011 | Controlled bootstrap evidence and transition conditions |

No dependency in this manifest grants authority. Authority is determined by the Constitution and
the approved Matrix, subject to effectiveness conditions.

## 6. Approval summary

| Item | Disposition |
|---|---|
| WP-001 Constitutional Authority | Approved and constitutionally frozen |
| WP-002 Authority & Decision Matrix | Approved after F-01/F-02 emergency-boundary clarification |
| AIOS v0.1.0 Foundations release | NOT READY; not approved by this record |
| WP-003 Reference Architecture | Not started; this record does not begin it |
| Constitutional bootstrap | Not executed; no retrospective legitimacy inferred |
| First Git commit | Not created; recommended only |
| First annotated tag | Not created; recommended only |
| Public open-source release | Not authorized by this record |

The approval basis for WP-001 and WP-002 is the current baseline approval instruction. This record
does not fabricate separate approval minutes, signatures, hashes, or authority appointments that are
not present in the repository.

## 7. Baseline integrity summary

### 7.1 Integrity state

- Current branch: `main`.
- Git commit count: zero.
- Tracked files: zero.
- Repository files observed outside `.git` before creation of this record: 60.
- The controlled [Current Repository Inventory](../register/current-inventory.md) reports 61 files and is reconciled to the present working tree; repository-wide asset registration remains incomplete.
- No cryptographic source revision exists yet.
- No `LICENSE` file is present; the repository cannot yet be represented as licensed open-source software.
- The working tree contains uncommitted repository content. This record does not stage or commit it.

### 7.2 Integrity conclusion

The repository is prepared for baseline review but is not yet demonstrably reproducible as an
immutable engineering baseline. The first commit must establish the source revision used by all
integrity and release records.

The Programme status has now been reconciled to WP-002 approval for baseline control. Navigation and
provisional inventory views that still describe WP-002 as under review remain separately identified
as reconciliation items; this record does not silently override those governed views.

## 8. First Git baseline recommendations

### 8.1 Recommended commit message

```text
chore(baseline): establish first AIOS governance baseline
```

The message deliberately avoids claiming that AIOS v0.1.0 Foundations is released.

### 8.2 Recommended annotated Git tag

```text
aios-baseline-000001
```

Recommended tag annotation:

```text
AIOS first immutable governance baseline.
WP-001 and WP-002 approved for baseline control.
AIOS v0.1.0 Foundations remains NOT READY and is not released by this tag.
```

The tag must reference the actual first baseline commit. It must not be created before the commit
has been reviewed and the baseline manifest reconciled.

### 8.3 Recommended repository milestone

**AIOS Foundations Baseline 000001 — Governance Control Plane**

Milestone purpose: establish the first reproducible repository snapshot containing the approved
WP-001 and WP-002 governance foundations. The milestone is not a public release milestone.

## 9. Post-baseline change control

After the first immutable baseline, the following assets become change-controlled:

### 9.1 Constitutional and governance controls

- AIOS-0001 Constitution: constitutional defect evidence or formal amendment process required.
- AIOS-GOV-CORE-000003: immutable WP-001 freeze evidence; corrections require addenda or successor records.
- AIOS-GOV-CORE-000002 Inventory: new or materially changed governance action must be registered before Matrix changes.
- AIOS-GOV-CORE-000001 Matrix: route changes require Inventory traceability and applicable independent review.
- AIOS-GOV-CORE-000004: baseline membership, versions, dependencies, and integrity references require controlled revision.

### 9.2 Framework, programme, and register controls

- AIOS-0000A Architecture Framework: controlled architecture-framework change process.
- AIOS-0002 Engineering Asset Register and Master Index: controlled identity, metadata, ownership, and relationship changes.
- AIOS-PROGRAM-0001: controlled programme change for scope, dependencies, milestones, status, or acceptance criteria.
- AIOS-0000 Operating Charter: controlled revision under its stated authority boundary.

### 9.3 Historical and release records

- AIOS-REV-0002 and AIOS-TSC-0001: immutable historical records; corrections require controlled successor or addendum records.
- AIOS-BOOT-0001: controlled constitutional evidence; no retrospective edits to establish legitimacy.
- Release manifests, integrity records, and future release packages: each release requires its own immutable version and integrity reference.

Baseline immutability does not prevent change. It requires every change to produce a new version,
preserve the prior record, update dependencies, and pass the applicable review and authority gate.

## 10. Baseline readiness and open conditions

The following conditions remain open before the recommended commit can be treated as a fully
reconciled immutable governance baseline:

1. complete repository-wide registration beyond the RR-001 baseline asset set;
2. reconcile any remaining navigation metadata with the approved WP-002 disposition;
3. preserve Register Custodian ownership and registration evidence for the baseline assets;
4. record the first Git commit integrity reference;
5. resolve licensing before representing the repository as open-source software; and
6. preserve the explicit NOT READY status of AIOS v0.1.0 Foundations.

These conditions do not reopen WP-001 or WP-002 design. They are baseline packaging and evidence
conditions. WP-003 remains outside this activity.

## 11. References

- [AIOS-0001 Constitution](AIOS-0001-constitution.md)
- [AIOS-GOV-CORE-000001 Authority & Decision Matrix](AIOS-GOV-CORE-000001-authority-and-decision-matrix.md)
- [AIOS-GOV-CORE-000002 Governance Authority Inventory](AIOS-GOV-CORE-000002-governance-authority-inventory.md)
- [AIOS-GOV-CORE-000003 Constitutional Baseline Freeze Record](AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md)
- [AIOS-0000A Architecture Framework](../architecture/AIOS-0000A-architecture-framework.md)
- [AIOS-0002 Engineering Asset Register](../register/AIOS-0002-engineering-asset-register.md)
- [AIOS-PROGRAM-0001 Foundations Delivery Plan](../operations/AIOS-PROGRAM-0001-foundations-delivery-plan.md)
- [AIOS-REV-0002 Release Readiness Assessment](../reviews/AIOS-REV-0002-release-readiness-assessment.md)
- [AIOS-TSC-0001 Resolution](AIOS-TSC-0001-resolution-rev-0002.md)
- [AIOS-BOOT-0001 Initial Constitutional Adoption Instrument](AIOS-BOOT-0001-initial-constitutional-adoption-instrument.md)
- [AIOS Master Index](../index/README.md)
- [Provisional Current Repository Inventory](../register/current-inventory.md)

## 12. Change history

| Version | Date | Change | Authority or evidence |
|---|---|---|---|
| 0.1.0 | 2026-08-08 | Prepared the first Governance Baseline Freeze Record, approved asset list, version manifest, dependency manifest, integrity summary, and Git baseline recommendations. | AIOS Governance Baseline Package instruction; WP-001 and WP-002 approval disposition. |
| 0.2.0 | 2026-08-09 | Recorded WP-002 approval for baseline control and separated reconciled programme status from remaining navigation, registration, ownership, and effectiveness conditions. No constitutional or routing design changed. | AIOS Governance Baseline Finalisation instruction; WP-001 and WP-002 approval disposition. |
| 0.3.0 | 2026-08-09 | Recorded RR-001 registration of the WP-001/WP-002 baseline assets and deferred-action ownership metadata. No constitutional or routing design changed. | AIOS Repository Readiness Sprint RR-001; AIOS-0002 Appendix A. |
| 0.4.0 | 2026-08-09 | Recorded readiness for the first immutable Git baseline as a non-release engineering snapshot. Public release and AIOS v0.1.0 conditions remain open. | RR-001 final readiness assessment. |
| 0.4.0 + addendum (header version field intentionally unchanged) | 2026-08-23 | Appended §13 Addendum recording post-preparation facts with preserved temporal semantics: original preparation-time baseline state; subsequent baseline commit 56e3be39e8ad90196045f607c805af377f321cca; annotated tag `baseline/governance-v1` (tag object b76670c9e6bc9e8108a28f5433d7fbc3080d1543; tag target 56e3be39e8ad90196045f607c805af377f321cca); tag-name deviation from the §8.2 recommendation; subsequent licensing commit 43b137ef261af87edc7d7e34e28acabbb6177e94; remote-state separation; and non-effectiveness/non-release confirmations. No existing line of this record was modified. | Pre-implementation authority check: addendum permitted (B); W-4 evidence-integrity remediation instruction; append-only mechanism per §9.1 and this change history. |

**Validation status:** Prepared for baseline review; no commit or tag created.  
**Effective authority:** None created by this record.  
**Next action:** Reconcile the listed baseline conditions before creating the first immutable Git commit.

## 13. Addendum — Temporal Record of Baseline Establishment and Subsequent History

**Addendum status:** Append-only evidence addendum under §9.1 and §12 change control, recorded 2026-08-23. This addendum modifies no existing line of this record and preserves the temporal semantics of the original preparation. It is not a new governance decision and creates no authority.

### 13.1 Original freeze (preparation-time state)

- Preparation: 2026-08-08.
- Finalisation: 2026-08-09.
- Original baseline state at those dates: no Git commit existed yet; no tag existed yet; no LICENSE/NOTICE file existed yet.

The original header lines of this record — the recommended baseline identifier AIOS-GIT-BASELINE-000001 ("not yet created"), "Repository state: … no Git commit exists", and "tag not yet created" — are temporally bounded statements describing this preparation-time state on 2026-08-08/09. They were accurate when written, remain accurate as historical statements of that moment, and are intentionally left unchanged; they are explained, not retracted, by this addendum.

### 13.2 Baseline established subsequently

After finalisation, the first immutable baseline was established as:

| Item | Value |
|---|---|
| Baseline commit | 56e3be39e8ad90196045f607c805af377f321cca (2026-08-09) |
| Baseline tag | `baseline/governance-v1` |
| Annotated tag object | b76670c9e6bc9e8108a28f5433d7fbc3080d1543 |
| Tag target | 56e3be39e8ad90196045f607c805af377f321cca |

### 13.3 Tag-name deviation (historical fact only)

The recommended tag name in §8.2 was different (`aios-baseline-000001`); the actual tag name created is `baseline/governance-v1`. This deviation is recorded here as historical fact only. The original recommendation in §8.2 is preserved verbatim and is not rewritten.

### 13.4 Subsequent commit

- Licensing commit: 43b137ef261af87edc7d7e34e28acabbb6177e94 (2026-08-12), which introduced LICENSE and NOTICE.

### 13.5 Temporal and integrity semantics

- Later commits do not modify the tagged baseline snapshot; the tagged snapshot at 56e3be39e8ad90196045f607c805af377f321cca remains immutable.
- Later commits do not acquire baseline membership; baseline membership remains exactly the tagged snapshot.
- The licensing commit occurred after the original baseline.
- No retroactive licensing existed at the original baseline: at preparation time no LICENSE file was present (§7.1), and the licensing commit did not alter that earlier state.
- No bootstrap occurred; constitutional transition has not been executed.
- The Authority & Decision Matrix and Governance Authority Inventory remain non-effective.
- AIOS v0.1.0 Foundations remains NOT READY.
- No release status changed through any event recorded in this addendum or through the addendum itself.

### 13.6 Remote state (recorded for integrity separation)

The repository has a remote `origin`. At recording time, local branch `main` pointed to the licensing commit 43b137ef261af87edc7d7e34e28acabbb6177e94, and `origin/main` contained that same history plus three subsequent commits (3d7380d, 5a46800, 0f8fcd0 — README.md, SECURITY.md, and CODE_OF_CONDUCT.md updates dated 2026-08-12). For clarity:

- Original baseline: only the tagged snapshot 56e3be39e8ad90196045f607c805af377f321cca.
- Subsequent local history: the licensing commit 43b137ef261af87edc7d7e34e28acabbb6177e94 plus uncommitted working-tree changes.
- Subsequent origin/main history: the three commits listed above.

The origin/main commits are subsequent repository history only. They do not belong to the baseline, do not acquire baseline membership, and do not change any status recorded in this record or its addendum.

### 13.7 Addendum non-effectiveness

This addendum is evidence-only. It allocates no identifier, executes no lifecycle transition, activates no authority, and does not authorize acceptance, effectiveness, conformance, release, or ratification of any asset.
