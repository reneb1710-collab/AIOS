# AIOS-GOV-CORE-000002 — Governance Authority Inventory

**Asset identifier:** AIOS-GOV-CORE-000002  
**Asset class:** GOV  
**Asset subtype:** Governance Authority Inventory  
**Domain:** CORE  
**Asset version:** 0.4.0  
**Document status:** Draft for Independent Review  
**Review state:** Draft  
**Release state:** Future  
**Registration status:** Registered  
**Programme work package:** WP-002 — Authority & Decision Matrix  
**Created date:** 2026-08-08  
**Updated date:** 2026-08-09  
**Change reference:** RR-001 metadata registration; no new governance action, authority, or decision class  
**Effective date:** Not effective  
**Canonical location:** docs/governance/AIOS-GOV-CORE-000002-governance-authority-inventory.md  
**Repository and branch:** AIOS local working tree; branch not evidenced in the current record  
**Access classification:** Public engineering draft  
**Risk classification:** High — governance coverage and authority traceability  
**Author:** WP-002 implementation team  
**Maintainer:** Records and Asset Register Custodian  
**Reviewer:** Independent Review Authority  
**Architecture owner:** Architecture Authority  
**Release owner:** Release Authority  
**Governance authority:** Constitutional Authority exercised by the TSC under AIOS-0001 Section 018 — not yet operationally appointed  
**Normative status:** Normative governance-action inventory; non-effective until applicable authority conditions exist  
**Lifecycle state:** Registered / Draft / Future / Not effective  
**Owning role:** Constitutional Authority  
**Reviewing role:** Independent Review Authority  
**Records custodian:** Records and Asset Register Custodian  
**Approval authority:** Technical Steering Committee for WP-002 baseline control  
**Dependencies:** AIOS-0001 Constitution; AIOS-0000A Architecture Framework; AIOS-0002 Engineering Asset Register; AIOS-GOV-CORE-000003  
**Traceability:** G-01–G-60; AIOS-GOV-CORE-000001; WP-001; WP-002; WP-009 evidence  
**Support window:** Not established  
**Conformance claim:** None  
**Integrity reference:** Pending repository source revision  

## 1. Purpose

This document is the normative Governance Authority Inventory for AIOS. It normalizes the
governance actions already authorized or described by the Constitution, Architecture Framework,
Operating Charter, TSC Resolution, programme, and existing Authority & Decision Matrix.

The inventory is the governing specification for the Authority & Decision Matrix. It defines the
set of actions that the matrix must account for; it does not itself approve, reject, amend, appoint,
release, declare conformance, or execute governance.

The governing dependency is:

Constitution -> Architecture Framework -> Governance Authority Inventory ->
Authority & Decision Matrix -> Operational Governance

The inventory does not create authority. The Constitution remains the controlling source for
constitutional authority, precedence, reserved powers, thresholds, conflict controls, appeals,
emergency powers, and amendment authority. The Architecture Framework remains the controlling source
for architecture, lifecycle, evidence, conformance, and release concepts.

## 2. Scope and authority boundary

### 2.1 In scope

This asset:

- identifies every governance action normalized during the WP-002 Governance Coverage Analysis;
- preserves the existing identifiers G-01 through G-60;
- records each action's source, authority, classification, lifecycle stage, implementation status,
  routing status, and consuming work packages;
- defines the deterministic relationship between each inventory action and a matrix route; and
- records unresolved coverage so that no action is silently treated as governed.

### 2.2 Excluded from this asset

This asset does not:

- amend or interpret the Constitution;
- appoint, remove, delegate, or identify an authority holder;
- define a new decision class;
- add a route to the Authority & Decision Matrix;
- execute a governance or review exercise;
- replace a decision record, review record, release record, conformance record, or Asset Register
  record; or
- make any route effective merely by listing it.

WP-009 owns governance-exercise execution and produces operational evidence. WP-002 owns the
inventory and matrix design. The applicable authority owns each substantive decision.

## 3. Source and normalization rules

The following abbreviations are used in the inventory:

| Abbreviation | Source |
|---|---|
| C | AIOS-0001 Constitution |
| AF | AIOS-0000A Architecture Framework |
| OC | AIOS-0000 Operating Charter |
| M | AIOS-GOV-CORE-000001 Authority & Decision Matrix |
| P | AIOS-PROGRAM-0001 Foundations Delivery Plan |
| TSC | AIOS-TSC-0001 Resolution of Release Readiness Review REV-0002 |

Normalization rules:

1. An inventory identifier represents one governance action, not one document or one authority.
2. Repeated references to the same action are normalized to one identifier.
3. A supporting review, evidence, or record activity is not treated as a second substantive
   approval route.
4. A compound proposal may consume several inventory actions, but the matrix classification
   procedure must select one primary route for each substantive decision record.
5. An action with no deterministic matrix route is recorded as unresolved. It is not treated as
   implicitly governed.
6. No identifier is effective until the inventory, matrix, required evidence, and applicable
   approvals are registered and approved through the existing governance process.

## 4. Status definitions

### 4.1 Implementation status

| Value | Meaning |
|---|---|
| Source-defined; draft route | The authoritative source describes the action and the current matrix contains a draft route. |
| Source-defined; execution evidence pending | The action is defined, but its operational exercise or evidence is owned by WP-009 and has not been completed. |
| Source-defined; external dependency | The action depends on an external legal, licensing, repository, or ownership decision not evidenced in the current repository. |

### 4.2 Routing status

| Value | Meaning |
|---|---|
| Fully routed | One deterministic matrix route is identified for the action. |
| Partially routed | A related matrix route exists, but the action's exact boundary, evidence, or terminal disposition is incomplete. |
| Deferred | The action is explicitly sequenced or constitutionally bounded for later routing or execution; the deferral has an identified authority, condition, and downstream work package. |
| Excluded | The authoritative source explicitly places the action outside the Authority & Decision Matrix; the exclusion rationale is recorded. |
| Unrouted | No matrix route or approved deferred/excluded disposition is identified. |
| Ambiguous | More than one candidate route exists or the primary route cannot be selected deterministically. |

## 5. Governance Authority Inventory

The table is the complete normalized inventory produced by the current Governance Coverage
Analysis. The listed route and status describe the current draft state; they do not confer
operational authority.

| Identifier | Governance action | Originating document and clause | Classification | Authority | Lifecycle stage | Implementation status | Routing status | Route or disposition | Downstream consuming work packages |
|---|---|---|---|---|---|---|---|---|---|
| G-01 | Initial constitutional adoption | C Section 018.735-743 | Constitutional | Founding Authority, transitioning to Constitutional Authority | Bootstrap | Source-defined; controlled deferral | Deferred | Bootstrap is a constitutional establishment process, not an ordinary matrix decision; defer operational evidence until bootstrap execution and validation | WP-001, WP-002, WP-011 |
| G-02 | Inaugural TSC appointment | C Section 018.735-739 and 018.774 | Constitutional | Founding Authority, transitioning to Constitutional Authority | Bootstrap | Source-defined; controlled deferral | Deferred | Bootstrap appointment is governed exclusively by C Section 018; defer operational evidence until bootstrap execution and validation | WP-001, WP-002, WP-011 |
| G-03 | Transition from founding authority to constitutional governance and TSC acceptance | C Section 018.747 | Constitutional | Founding Authority and inaugural TSC | Bootstrap | Source-defined; controlled deferral | Deferred | Transition is evidence-gated under C Section 018 and cannot use ordinary appeal or matrix approval; defer until validation evidence exists | WP-001, WP-002, WP-011 |
| G-04 | Founding Authority expiry or sunset | C Section 018.747-749 | Constitutional | Constitutional Authority exercised by the TSC | Bootstrap | Source-defined; controlled deferral | Deferred | Sunset is automatic and non-extendable under C Section 018; defer operational evidence until bootstrap execution and validation | WP-001, WP-002, WP-011 |
| G-05 | Constitutional amendment | C Section 018 and 030.1345-1378 | Constitutional | Constitutional Authority exercised by the TSC | Constitutional maintenance | Source-defined; draft route | Fully routed | M-01 | WP-001, WP-002, WP-009, WP-011 |
| G-06 | Bounded constitutional interpretation | C Section 018.763 and 018.865-867 | Constitutional | Constitutional Authority exercised by the TSC | Constitutional maintenance | Source-defined; controlled deferral | Deferred | F-01 remains explicitly deferred to the next WP-002 closure batch; no route is implemented by this synchronization | WP-001, WP-002, WP-009 |
| G-07 | Permanent constitutional interpretation | C Section 018.790 and 030.1376 | Constitutional | Constitutional Authority exercised by the TSC | Constitutional maintenance | Source-defined; draft route | Fully routed | M-01 | WP-001, WP-002, WP-009, WP-011 |
| G-08 | TSC member appointment, removal, and succession | C Section 018.776-780 | Constitutional | Constitutional Authority exercised by the TSC | Authority administration | Source-defined; draft route | Fully routed | M-02 | WP-001, WP-002, WP-009, WP-011 |
| G-09 | Appointment, confirmation, or replacement of delegated authorities | C Section 018.764 and 018.800-812; M Section 8 | Constitutional | Constitutional Authority exercised by the TSC | Authority administration | Source-defined; draft route | Fully routed | M-02 via GP-01 Delegation Governance; confirmation and replacement are classified as new delegation decisions under one reusable route | WP-001, WP-002, WP-009 |
| G-10 | Delegation of bounded authority | C Section 018.800-812; M Section 8 | Constitutional | Constitutional Authority exercised by the TSC | Authority administration | Source-defined; draft route | Fully routed | M-02 | WP-001, WP-002, WP-009 |
| G-11 | Permission for subdelegation | C Section 018.814; M Section 8 | Constitutional | Constitutional Authority exercised by the TSC | Authority administration | Source-defined; draft route | Fully routed | M-02 | WP-001, WP-002 |
| G-12 | Revocation of delegation | C Section 018.812; M Section 8 | Constitutional | Constitutional Authority exercised by the TSC | Authority administration | Source-defined; draft route | Fully routed | M-02 | WP-001, WP-002, WP-009 |
| G-13 | Delegation review or renewal | C Section 018.822; M Section 8 | Constitutional | Constitutional Authority exercised by the TSC | Authority administration | Source-defined; draft route | Fully routed | M-02 via GP-01 Delegation Governance; renewal is explicit, time-bounded, evidenced, and never implicit; expiry is terminal unless a new M-02 decision is approved | WP-001, WP-002, WP-009 |
| G-14 | Conflict disclosure, recusal, replacement, or invalidation | C Section 018.824-830; M Section 9 | Constitutional | Applicable authority under constitutional conflict controls | Authority administration | Source-defined; draft route | Fully routed | M-02 | WP-001, WP-002, WP-009 |
| G-15 | Appeal of a material decision | C Section 018.834-838; M Section 10 | Operational | Appeal Authority under the applicable constitutional or delegated route | Review and appeal | Source-defined; draft route | Fully routed | M-04 or M-05 selected by the original authority route; ordinary appeal does not apply to bootstrap establishment | WP-002, WP-009, WP-011 |
| G-16 | Appeal stay or interim remedy | C Section 018.838; M Section 10 | Operational | Appeal Authority under the applicable route | Review and appeal | Source-defined; draft route | Fully routed | M-04 or M-05 selected by the original route; remedy scope is bounded by that route and bootstrap establishment has no ordinary appeal stay | WP-002, WP-009 |
| G-17 | Emergency activation and containment | C Section 018.842-844; M Section 10.3 | Constitutional | Single Emergency Authority named in the activation record | Emergency | Source-defined; draft route | Fully routed | M-06 | WP-001, WP-002, WP-009, WP-010 |
| G-18 | Emergency suspension or confirmation | C Section 018.844; M Section 10.3 | Constitutional | Constitutional Authority exercised by the TSC after review | Emergency | Source-defined; draft route | Fully routed | M-06 via GP-02 Emergency Governance; reversible suspension, rollback, withdrawal, and isolation remain containment actions, while terminal confirmation, suspension, or termination is TSC-owned; durable release effects remain separate M-16 decisions | WP-001, WP-002, WP-009, WP-010 |
| G-19 | Emergency-authority renewal or extension | C Section 018.792 and 018.846 | Constitutional | Constitutional Authority exercised by the TSC | Emergency | Source-defined; controlled deferral | Deferred | GP-02 does not implement constitutional renewal. Absent a valid TSC renewal decision through G-19, emergency authority expires automatically; the Emergency Authority cannot renew itself | WP-001, WP-002, WP-009 |
| G-20 | Emergency expiry, termination, and transition to remediation | C Section 018.846 and 030.1382-1384 | Constitutional | Constitutional Authority exercised by the TSC for terminal expiry, termination, or transition; Emergency Authority only executes within its current containment boundary and provides evidence | Emergency | Source-defined; controlled deferral | Deferred | M-06 via GP-02 is complete for containment and automatic expiry; operational terminal and remediation evidence remains deferred to WP-009/WP-010, while any durable release-state transition is a separate M-16 decision | WP-001, WP-002, WP-009, WP-010 |
| G-21 | Amendment classification | C Section 030.1351-1358 | Operational | Constitutional Authority under the amendment procedure | Change control | Source-defined; draft route | Fully routed | M-01 via GP-03 Constitutional Governance; class is recorded and confirmed before review, with disputed classification blocked through M-03 | WP-001, WP-002, WP-009 |
| G-22 | Amendment registration, publication, and effective-date decision | C Section 030.1362-1378 | Operational | Constitutional Authority exercised by the TSC | Change control | Source-defined; draft route | Fully routed | M-01 via GP-03 for substantive approval and effective-date effect; M-19 is limited to post-approval publication or metadata recording | WP-001, WP-002, WP-005, WP-006 |
| G-23 | Constitutional review disposition | C Section 039.1725-1749 | Operational | Constitutional Authority exercised by the TSC after independent review | Review and appeal | Source-defined; draft route | Fully routed | M-01 via GP-03 when disposition changes or clarifies constitutional meaning; M-04 is reserved for a separate review challenge; Bootstrap Validation remains excluded | WP-001, WP-002, WP-009, WP-011 |
| G-24 | Finding closure and re-review | C Section 039.1759-1769; P WP-009 | Operational | Applicable decision authority after independent review | Review and appeal | Source-defined; execution evidence pending | Deferred | M-04/M-05 route is complete; WP-009 must produce the exercise and closure evidence, while the applicable decision authority remains the approver; Bootstrap Validation is excluded | WP-002, WP-009, WP-011 |
| G-25 | Appeal of a review finding | C Section 039.1767; M Section 10 | Operational | Appeal Authority under the applicable route | Review and appeal | Source-defined; draft route | Fully routed | M-04 or M-05 for ordinary constitutional reviews; Bootstrap Validation is not appealable under C Section 039 | WP-002, WP-009, WP-011 |
| G-26 | Bounded residual-risk acceptance | C Section 013 and 018.765; AF Section 12; M Section 6 | Operational | Risk Authority named in the effective delegation | Risk and acceptance | Source-defined; draft route | Fully routed | M-07 | WP-002, WP-007, WP-008, WP-009, WP-010, WP-011 |
| G-27 | Critical or reserved risk acceptance | C Section 018.790-794; AF Section 12; M Section 6 | Constitutional | Constitutional Authority exercised by the TSC | Risk and acceptance | Source-defined; draft route | Fully routed | M-08 | WP-001, WP-002, WP-007, WP-008, WP-009, WP-010, WP-011 |
| G-28 | Security control or exception | C Section 033; AF Sections 10 and 12; M Section 6 | Operational | Security Authority named in the effective delegation | Security | Source-defined; draft route | Fully routed | M-09 | WP-002, WP-007, WP-008, WP-009, WP-010 |
| G-29 | Privacy control or exception | C Section 034; AF Sections 10 and 12; M Section 6 | Operational | Privacy Authority named in the effective delegation | Privacy | Source-defined; draft route | Fully routed | M-10 | WP-002, WP-007, WP-008, WP-009, WP-010 |
| G-30 | Conformance claim or profile approval | AF Section 10; TSC Section 18; M Sections 6 and 11 | Operational | Conformance Authority named in the effective delegation | Conformance | Source-defined; draft route | Fully routed | M-15 | WP-002, WP-007, WP-008, WP-009, WP-010, WP-011 |
| G-31 | Conformance exception approval | AF Section 10.205 | Operational | Conformance Authority as primary; Constitutional Authority only for the separate reserved-risk decision | Conformance | Source-defined; draft route | Fully routed | M-15 via GP-04 Conformance Governance; reserved or Critical risk is a separate M-08 prerequisite and cannot be absorbed by the exception | WP-002, WP-007, WP-008, WP-009 |
| G-32 | Conformance suspension or revocation | AF Section 10.205; M Section 6 | Operational | Conformance Authority named in the effective delegation | Conformance | Source-defined; draft route | Fully routed | M-15 | WP-002, WP-007, WP-009, WP-010 |
| G-33 | Conformance restoration or revalidation | AF Section 10.205; M Sections 6 and 11 | Operational | Conformance Authority named in the effective delegation | Conformance | Source-defined; execution evidence pending | Deferred | M-15 route is complete; restoration and revalidation evidence is produced by WP-007/WP-009 and consumed by any later M-16 release decision | WP-002, WP-007, WP-008, WP-009, WP-010 |
| G-34 | Release inclusion, currentness, and support boundary | C Section 018.767 and 018.881; AF Sections 5, 6, and 15; M Section 6 | Operational | Release Authority named in the effective delegation | Release | Source-defined; draft route | Fully routed | M-16 | WP-002, WP-007, WP-009, WP-010, WP-011 |
| G-35 | Release withdrawal or rollback | C Section 018.881; AF Section 5; P WP-010; M Sections 6 and 11 | Operational | Release Authority named in the effective delegation | Release | Source-defined; draft route | Fully routed | M-16 | WP-002, WP-009, WP-010, WP-011 |
| G-36 | Release exception or time-bound waiver | TSC Section 18; AF Sections 10 and 15 | Operational | Release Authority as primary; Constitutional Authority only for a separate reserved-risk or ratification decision | Release | Source-defined; draft route | Fully routed | M-16 via GP-05 Release Governance; waiver scope and expiry are explicit, conformance and reserved-risk prerequisites remain independent, and v1.0 ratification remains M-17 | WP-001, WP-002, WP-007, WP-008, WP-009, WP-010, WP-011 |
| G-37 | Final AIOS v1.0 ratification | C Section 018.790-794; P WP-011; TSC Sections 18-20 | Constitutional | Constitutional Authority exercised by the TSC | Ratification | Source-defined; draft route | Fully routed | M-17 | WP-001, WP-002, WP-009, WP-010, WP-011 |
| G-38 | Artifact lifecycle transition | AF Section 5; OC Section 15 | Operational | Primary authority selected by GP-07 according to the requested effect | Asset lifecycle | Source-defined; draft route | Fully routed | M-18 for substantive lifecycle transition, M-19 for record-only change, or M-11/M-16 when the requested effect is architecture or release; GP-07 selects exactly one | WP-002, WP-005, WP-006 |
| G-39 | Artifact deprecation, supersession, archival, or removal | C Section 031; AF Section 19; M Section 6 | Operational | Primary Decision Authority selected by the registered substantive class | Asset lifecycle | Source-defined; draft route | Fully routed | M-18 | WP-002, WP-005, WP-006, WP-009, WP-010 |
| G-40 | Asset registration, identity, metadata, and index change | C Section 018.882; AF Section 4; M Section 6 | Operational | Records and Asset Register Custodian | Asset registration | Source-defined; draft route | Fully routed | M-19 | WP-002, WP-005, WP-006 |
| G-41 | Architecture boundary or architecture decision approval | AF Section 16; M Section 6 | Operational | Architecture Authority named in the effective delegation | Architecture | Source-defined; draft route | Fully routed | M-11 | WP-002, WP-003, WP-006, WP-007, WP-009 |
| G-42 | Requirements baseline or requirement change approval | AF Section 8; M Section 6 | Operational | Requirements Authority named in the effective delegation | Requirements | Source-defined; draft route | Fully routed | M-12 | WP-002, WP-004, WP-006, WP-007, WP-009 |
| G-43 | ADR approval, rejection, or release | AF Section 9; M Section 6 | Operational | ADR Authority named in the effective delegation | Engineering decision | Source-defined; draft route | Fully routed | M-13 | WP-002, WP-003, WP-004, WP-006, WP-009 |
| G-44 | Domain standard, policy, specification, or workflow approval | AF Section 16; M Section 6 | Operational | Domain Authority named in the effective delegation | Domain governance | Source-defined; draft route | Fully routed | M-14 | WP-002, WP-003, WP-004, WP-006, WP-007, WP-009 |
| G-45 | Review assignment, execution, and finding disposition | C Section 039; AF Section 11; P WP-009 | Operational | Applicable review or decision authority; WP-009 executes the exercise | Review | Source-defined; execution evidence pending | Deferred | M-04/M-05 substantive route is complete; WP-009 owns execution evidence and the applicable authority disposes of findings; Bootstrap Validation is excluded | WP-002, WP-009, WP-011 |
| G-46 | Quality gate decision G0-G5 | AF Section 15; P Sections 10-12 | Operational | Primary authority selected by GP-06 according to the gate’s requested effect | Quality gate | Source-defined; draft route | Fully routed | GP-06 Programme Governance classifies the requested effect once; M-11, M-12, M-13, M-14, M-15, M-16, or M-19 is selected and the programme owner supplies evidence without becoming a parallel approver | WP-002, WP-003, WP-004, WP-006, WP-007, WP-008, WP-009, WP-010 |
| G-47 | Engineering Work Package status and acceptance | AF Section 7; P Sections 7 and 10 | Operational | Primary authority selected by GP-06 according to the status or acceptance effect | Programme control | Source-defined; draft route | Fully routed | GP-06 classifies status, acceptance, evidence, and release effects; M-19 records status, while substantive M-11/M-12/M-13/M-14/M-15/M-16 routes are selected by requested effect | WP-001, WP-002, WP-009, WP-010, WP-011 |
| G-48 | Baseline approval, publication, and effective transition | AF Sections 6 and 15; P WP-010; M Sections 6 and 11 | Operational | Authority assigned by the affected baseline and release route | Baseline and release | Source-defined; draft route | Fully routed | M-16 | WP-002, WP-003, WP-004, WP-005, WP-006, WP-007, WP-008, WP-009, WP-010, WP-011 |
| G-49 | Compatibility and migration approval | AF Sections 6 and 19; P WP-010 | Operational | Primary authority selected by GP-07 according to the requested effect | Migration | Source-defined; draft route | Fully routed | GP-07 classifies the primary effect as M-11 for architecture or migration, M-16 only when release state changes, or M-18/M-19 for lifecycle or record-only effects | WP-002, WP-003, WP-006, WP-007, WP-010 |
| G-50 | Architecture Framework amendment or change approval | AF Sections 19 and 22; TSC Section 17 | Operational | Primary authority selected by GP-07; Constitutional Authority applies only when constitutional authority or precedence is affected | Framework maintenance | Source-defined; draft route | Fully routed | GP-07 selects M-01 when constitutional authority or precedence changes and M-11 for bounded Framework or architecture change; unresolved precedence fails closed | WP-001, WP-002, WP-003, WP-009, WP-011 |
| G-51 | TSC finding disposition: accept, modify, defer, or reject | TSC Sections 2-6; OC Section 24 | Operational | Technical Steering Committee | Governance review | Source-defined; controlled deferral | Deferred | TSC finding-disposition routing is deferred to a later WP-002 closure batch; no route is implemented by this synchronization | WP-001, WP-002, WP-009, WP-011 |
| G-52 | Release-readiness decision affecting release state, excluding final AIOS v1.0 ratification | C Section 018.767; AF Sections 15-16; TSC Sections 18-20; OC Section 24 | Operational | Release Authority named in the effective delegation, with TSC review where the Constitution reserves the release decision | Release readiness | Source-defined; draft route | Fully routed | M-16; G-37 separately owns final AIOS v1.0 ratification through M-17 | WP-001, WP-002, WP-009, WP-010, WP-011 |
| G-53 | Programme milestone and work-package acceptance | P Sections 9-10 | Operational | Primary authority selected by GP-06 according to the milestone or acceptance effect | Programme control | Source-defined; draft route | Fully routed | GP-06 selects one substantive route by requested effect; programme evidence cannot approve architecture, requirements, conformance, release, risk, or constitutional change in parallel | WP-001, WP-002, WP-009, WP-010, WP-011 |
| G-54 | Governance exercise execution | P WP-009; C Section 039; AF Section 11; M Sections 3.2 and 6 | Operational | WP-009 as execution owner; applicable substantive authority remains decision authority | Review and governance exercise | Source-defined; execution evidence pending | Fully routed | Execution owner is explicit; substantive decisions route through M-01 to M-19 | WP-001, WP-002, WP-009 |
| G-55 | Security incident disclosure, containment, remediation, and post-incident review | AF Section 20; C Section 033 and 018.844 | Operational | Security Authority for containment; applicable authority for disclosure, remediation, or review effect | Operations and security | Source-defined; execution evidence pending | Deferred | M-06/M-09 and the applicable review or release route are complete after GP-08-style decomposition; WP-009/WP-010 evidence remains pending and no compound action is approved as one route | WP-002, WP-007, WP-008, WP-009, WP-010 |
| G-56 | Fork divergence and conformance claim | AF Sections 10 and 20 | Operational | Conformance Authority for the claim; Release Authority if release state changes | Conformance and release | Source-defined; draft route | Fully routed | M-15 owns the conformance claim; a distinct release-state effect is M-16, with the primary decision selected before approval and no parallel conformance/release approval | WP-007, WP-008, WP-010 |
| G-57 | Historical correction, addendum, or successor record | C Section 018.749 and 039.1769; AF Section 18 | Operational | Records and Asset Register Custodian for record form; original authority for substantive successor decision | Records and historical integrity | Source-defined; execution evidence pending | Deferred | M-19 record-form route and original-class successor route are complete; controlled addendum or successor-record evidence remains with WP-005/WP-006/WP-009 | WP-005, WP-006, WP-009, WP-011 |
| G-58 | Traceability, authority/classification conflict, orphan, or unresolved-link disposition | AF Sections 8 and 18; M Section 5.2 | Operational | Constitutional Authority for unresolved authority or classification conflict; Records Custodian for record integrity | Traceability and records | Source-defined; draft route | Fully routed | M-03 owns unresolved authority or classification conflict; M-19 is selected only for the resulting record-integrity change, never as a parallel substantive approval | WP-002, WP-005, WP-006, WP-008, WP-009 |
| G-59 | Operations, support, recovery, or continuity decision | OC Section 17; AF Sections 19-20; P WP-010 | Operational | Primary authority selected by GP-08 according to the requested effect | Operations and release | Source-defined; draft route | Fully routed | GP-08 selects M-06 for emergency containment, M-16 for release/support effect, M-18 for lifecycle transition, or M-13 for the residual consequential operational decision | WP-008, WP-009, WP-010, WP-011 |
| G-60 | AIOS name, licence, repository, or conformance-mark ownership decision | TSC Section 16.755-769; C Section 018.916; OC Section 25 | Operational | Technical Steering Committee, subject to legal and ownership evidence | External ownership and identity | Source-defined; controlled deferral | Deferred | External/legal ownership disposition is deferred to a later WP-002 closure batch; no route is implemented and no legal status is inferred | WP-001, WP-002, WP-011 |

## 6. Inventory-to-Matrix traceability

The Authority & Decision Matrix is the implementation of this inventory. The matrix may not add
an unlisted substantive governance action. A proposed new action must first be registered as an
inventory revision, reviewed under the existing change process, and then assigned a matrix route.

### 6.1 Matrix route mapping

The following mapping covers every current matrix row. It identifies the inventory actions that the
row implements; it does not add rows or alter the row authorities.

| Matrix row | Decision class | Inventory identifiers |
|---|---|---|
| M-01 | Constitutional adoption, amendment, or permanent interpretation | G-05, G-07 |
| M-02 | TSC appointment, removal, delegation, succession, or revocation | G-08, G-09, G-10, G-11, G-12, G-13, G-14 |
| M-03 | Authority or classification dispute | G-58 |
| M-04 | Appeal or re-review of a constitutional or TSC decision | G-15, G-16, G-23, G-24, G-25 |
| M-05 | Appeal or re-review of a delegated decision | G-15, G-16, G-25 |
| M-06 | Emergency containment | G-17, G-18, G-20, G-55, G-59 |
| M-07 | Bounded residual-risk acceptance | G-26 |
| M-08 | Critical constitutional, governance, security, privacy, safety, or reserved risk acceptance | G-27 |
| M-09 | Security control or security exception | G-28, G-55 |
| M-10 | Privacy control, data-use, retention, or privacy exception | G-29 |
| M-11 | Architecture boundary, interface, dependency, or architecture decision | G-41, G-49, G-50 |
| M-12 | Requirements baseline or requirement change | G-42 |
| M-13 | ADR or consequential engineering decision | G-43 |
| M-14 | Domain standard, policy, specification, or workflow | G-44 |
| M-15 | Conformance claim, profile status, suspension, or revocation | G-30, G-31, G-32, G-33, G-56 |
| M-16 | Release inclusion, currentness, withdrawal, rollback, or support boundary | G-34, G-35, G-36, G-48, G-52, G-56, G-59 |
| M-17 | Final AIOS v1.0 ratification | G-37 |
| M-18 | Deprecation, supersession, archival, removal, or withdrawal | G-38, G-39, G-49, G-59 |
| M-19 | Asset identity, metadata, relationship, location, or index change | G-22, G-40, G-57, G-58 |

### 6.2 Inventory disposition

Every authorized action now has either a complete deterministic route or an explicit controlled
deferral:

- **Fully routed:** G-05, G-07, G-08, G-09, G-10, G-11, G-12, G-13, G-14, G-15, G-16,
  G-17, G-18, G-21, G-22, G-23, G-25, G-26, G-27, G-28, G-29, G-30, G-31, G-32,
  G-34, G-35, G-36, G-37, G-38, G-39, G-40, G-41, G-42, G-43, G-44, G-46, G-47,
  G-48, G-49, G-50, G-52, G-53, G-54, G-56, G-58, and G-59.
- **Partially routed:** None.
- **Deferred:** G-01, G-02, G-03, G-04, G-06, G-19, G-20, G-24, G-33, G-45, G-51,
  G-55, G-57, and G-60.
- **Excluded:** None.
- **Unrouted:** None.
- **Ambiguous:** None.

G-01 through G-04 are controlled constitutional deferrals, not missing ordinary matrix routes:
Section 018 defines bootstrap as a separate establishment process whose evidence and transition
conditions must be completed before constitutional governance becomes active. G-06, G-19, G-51,
and G-60 remain explicitly sequenced or externally dependent. G-20, G-24, G-33, G-45, G-55, and
G-57 have complete governance routes but require operational exercise or evidence from downstream
work packages. No route is effective merely because a deferral is recorded. G-52 is now limited to
release-state effect; final AIOS v1.0 ratification remains G-37.

### 6.3 WP-001 constitutional synchronization

The approved WP-001 baseline affects the following inventory relationships:

- G-01 through G-04 now reference the Section 018 bootstrap establishment process and carry a
  controlled deferral rather than an unrouted status.
- G-15, G-16, G-23, G-24, G-25, and G-45 explicitly distinguish ordinary review and appeal routes
  from Independent Bootstrap Validation, which Section 039 excludes.
- No new governance action, authority, delegation, appeal route, or matrix decision class is
  introduced by this synchronization.
- The deferrals do not execute bootstrap, extend founding authority, or imply that constitutional
  transition has occurred.

### 6.4 G-52 resolution

G-52 was ambiguous because its normalized action name combined the release-state decision described
by the release and readiness sources with the separate final AIOS v1.0 ratification decision. The
authoritative sources and the Matrix classification procedure treat those as different requested
effects. G-52 is therefore scoped to release-state effect and routes to M-16. G-37 remains the
single inventory action for final AIOS v1.0 ratification and routes to M-17.

This is a scope clarification within the existing inventory identifier. It does not split the
action set, add an authority, or make either route effective before the applicable approval and
release evidence exists.

### 6.5 Pattern references

The remaining WP-002 routing work is implemented through reusable models in the Authority &
Decision Matrix. These references do not create new authorities, decision classes, or work packages.

| Pattern | Inventory actions | Matrix implementation |
|---|---|---|
| GP-01 Delegation Governance | G-09, G-13 | M-02 |
| GP-02 Emergency Governance | G-18; G-20 terminal-evidence branch; G-19 excluded and deferred | M-06; durable release effects use M-16 |
| GP-03 Constitutional Governance | G-21, G-22, G-23 | M-01, M-03, M-04, M-19 as conditionally selected |
| GP-04 Conformance Governance | G-31 | M-15, with M-08 or M-16 only as separate prerequisites or effects |
| GP-05 Release Governance | G-36 | M-16, consuming applicable M-15 and M-08 prerequisites |
| GP-06 Programme Governance | G-46, G-47, G-53 | M-11 through M-16 or M-19 by requested effect |
| GP-07 Architecture and Lifecycle Governance | G-38, G-49, G-50 | M-01, M-11, M-16, M-18, or M-19 by requested effect |
| GP-08 Operational Governance | G-59 | M-06, M-13, M-16, or M-18 by requested effect |

## 7. Coverage statistics

Coverage is calculated over the 60 normalized inventory actions, not over the number of matrix
rows.

| Measure | Count | Calculation |
|---|---:|---|
| Authorized inventory actions | 60 | G-01 through G-60 |
| Fully routed actions | 46 | 46 / 60 = 76.7% |
| Partially routed actions | 0 | 0 / 60 = 0.0% |
| Deferred actions | 14 | 14 / 60 = 23.3% |
| Excluded actions | 0 | 0 / 60 = 0.0% |
| Unrouted actions | 0 | 0 / 60 = 0.0% |
| Ambiguous actions | 0 | 0 / 60 = 0.0% |
| Actions with an active complete route or controlled deferral | 60 | (46 + 14) / 60 = 100.0% |
| Actions with an explicit inventory state, including ambiguity | 60 | 60 / 60 = 100% |
| Fully deterministic route or disposition coverage | 60 | 60 / 60 = 100.0% |
| Actions not fully deterministic | 0 | None |
| Matrix rows with inventory mappings | 19 | 19 / 19 = 100% |
| Inventory actions without a complete active matrix route | 14 | 14 controlled deferrals |

The 100% matrix-row mapping and 100% route-or-deferral coverage mean that no matrix row is orphaned
and no authorized action is left partially or ambiguously classified. The fourteen deferred actions
are explicit controls, not effective routes: four are bootstrap actions, four are intentionally
sequenced or externally dependent, and six await operational exercise or evidence. G-52 no longer
contributes an ambiguity.

## 8. Governance and change control

This asset remains non-effective until:

1. the Register Custodian confirms identity, metadata, and location;
2. Independent Review verifies the inventory against the authoritative source documents;
3. the Authority & Decision Matrix records the inventory as its governing specification and
   preserves bidirectional traceability;
4. every inventory action is fully routed or has an approved deferred disposition; and
5. the applicable approval and release evidence exists.

An inventory change is required before a matrix change when a proposed governance action is new,
 materially different, or cannot be traced to an existing identifier. A matrix route change must
reference the affected inventory identifier or identifiers. Historical review and TSC records are
immutable; a correction to history must be recorded as an addendum, clarification, or successor
record under the existing process.

## 9. Risks and remaining blockers

| Risk or blocker | Consequence | Treatment |
|---|---|---|
| Deferred actions depend on constitutional, operational, or external evidence. | A complete route could be mistaken for an effective governance outcome. | Preserve explicit deferral, require the named downstream evidence, and keep the Matrix non-effective until the applicable gate is satisfied. |
| Bootstrap actions G-01 through G-04 are not operationally established. | Constitutional legitimacy and transition cannot be proven by the matrix. | WP-001 baseline approval does not execute bootstrap; preserve the controlled deferrals and do not infer authority. |
| Bounded interpretation G-06 is not explicitly routed. | A constitutional action could be confused with an ADR or domain decision. | Preserve F-01 as deferred; do not silently route it in this refactor. |
| Emergency renewal G-19 is deferred. | Emergency authority could be extended without a deterministic constitutional route. | GP-02 does not implement renewal; absent a valid TSC G-19 decision, emergency authority expires automatically. |
| TSC finding disposition G-51 is not separately routed. | Governance review outcomes could be recorded without an explicit matrix path. | Preserve the controlled deferral and keep the coverage finding open. |
| G-52 previously combined release readiness and v1.0 ratification. | One inventory action could select two primary routes. | Resolved by scoping G-52 to release-state effect and retaining G-37 for final v1.0 ratification. |
| G-60 depends on external ownership and legal evidence. | Identity, licensing, or conformance-mark decisions could be unsupported. | Keep as a controlled deferral and external dependency; do not fabricate legal or ownership status. |

## 10. References

- [AIOS-0001 — AI Operating System Constitution](AIOS-0001-constitution.md)
- [AIOS-0000A — Architecture Framework Specification](../architecture/AIOS-0000A-architecture-framework.md)
- [AIOS-0000 — Operating Charter](AIOS-0000-operating-charter.md)
- [AIOS-GOV-CORE-000001 — Authority & Decision Matrix](AIOS-GOV-CORE-000001-authority-and-decision-matrix.md)
- [AIOS-0002 — Engineering Asset Register & Master Index](../register/AIOS-0002-engineering-asset-register.md)
- [AIOS-PROGRAM-0001 — Foundations Delivery Plan](../operations/AIOS-PROGRAM-0001-foundations-delivery-plan.md)
- [AIOS-TSC-0001 — Resolution of Release Readiness Review REV-0002](AIOS-TSC-0001-resolution-rev-0002.md)
- [AIOS-REV-0002 — Release Readiness Assessment](../reviews/AIOS-REV-0002-release-readiness-assessment.md)
- [AIOS-GOV-CORE-000003 — Constitutional Baseline Freeze Record](AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md)

**Validation status:** Draft for Independent Review.  
**Effective authority:** None until inventory coverage, registration, review, and approval evidence exists.

## 11. Change history

| Version | Date | Change | Authority or evidence |
|---|---|---|---|
| 0.2.0 | 2026-08-08 | Scoped G-52 to release-state effect and retained G-37 as the sole final AIOS v1.0 ratification action. | G-52 root-cause resolution; Matrix v0.6.0 traceability update. |
| 0.3.0 | 2026-08-08 | Closed the remaining genuine WP-002 routing gaps through eight reusable governance patterns; reclassified operationally evidence-dependent actions as controlled deferrals and corrected route-complete classifications. | WP-002 Pattern-Driven Governance Closure; Matrix v0.7.0. |
| 0.4.0 | 2026-08-08 | Synchronized emergency expiry, deferred constitutional renewal, reversible containment, and durable release-state boundaries with GP-02. | WP-002 F-01/F-02 Emergency Governance Boundary Clarification; Matrix v0.8.0. |
