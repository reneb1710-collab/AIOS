# AIOS-GOV-CORE-000001 — Authority & Decision Matrix

**Asset identifier:** AIOS-GOV-CORE-000001 *(proposed; pending Register Custodian confirmation)*  
**Asset class:** GOV  
**Asset subtype:** Authority and Decision Matrix (derived implementation)  
**Domain:** CORE  
**Asset version:** 0.8.0  
**Document status:** Draft for Independent Review  
**Review state:** Draft  
**Release state:** Future  
**Registration status:** Proposed  
**Programme work package:** WP-002 — Authority & Decision Matrix  
**Governing specification:** [AIOS-GOV-CORE-000002 — Governance Authority Inventory](AIOS-GOV-CORE-000002-governance-authority-inventory.md)  
**Created date:** 2026-08-08  
**Updated date:** 2026-08-08  
**Effective date:** Not effective  
**Canonical location:** `docs/governance/AIOS-GOV-CORE-000001-authority-and-decision-matrix.md`  
**Repository and branch:** AIOS local working tree; branch not evidenced in the current record  
**Access classification:** Public engineering draft  
**Risk classification:** High — governance, authority, and release control  
**Author:** WP-002 implementation team  
**Maintainer:** Governance Authority — unassigned  
**Reviewer:** Independent Review Authority — to be assigned  
**Architecture owner:** Architecture Authority — holder not recorded  
**Release owner:** Release Authority — holder not recorded  
**Governance authority:** Constitutional Authority exercised by the TSC under [AIOS-0001 §018](AIOS-0001-constitution.md) — not yet operationally appointed  
**Support window:** Not established  
**Conformance claim:** None  
**Integrity reference:** Pending repository source revision  

## 1. Purpose

This document defines the operational authority and decision control plane required by WP-002 of
[AIOS-PROGRAM-0001 — Foundations Delivery Plan](../operations/AIOS-PROGRAM-0001-foundations-delivery-plan.md).

The [AIOS-GOV-CORE-000002 Governance Authority Inventory](AIOS-GOV-CORE-000002-governance-authority-inventory.md)
is the normative source for the governance actions that this matrix must account for. This matrix
is the derived implementation of that inventory: it assigns decision classes and operational
routes, but it does not create an unlisted governance action or constitutional power.

Its governing invariant is:

> **Every substantive governance decision shall have exactly one Primary Decision Authority.**

For each decision, the matrix separately identifies the Primary Decision Authority, Required
Reviewers, Required Consultees, Evidence Providers, Records Custodian, and Appeal Authority. A
decision may have supporting classes and supporting authorities, but no supporting authority may
approve the same substantive decision.

The matrix consumes constitutional authority from [AIOS-0001 — Constitution](AIOS-0001-constitution.md)
through the [Governance Authority Inventory](AIOS-GOV-CORE-000002-governance-authority-inventory.md).
It does not redefine constitutional authority, amend the Constitution, appoint a person or body, or
make any decision effective by its existence alone.

## 2. Authority boundary

AIOS-0001 §018 and §030 remain the controlling sources for constitutional authority, thresholds,
reserved powers, bootstrap limitations, conflict rules, appeals, emergency expiry, precedence, and
amendment. This matrix converts those rules into an operational routing model.

Until the matrix is independently reviewed, registered, and approved by the applicable authority:

- the asset remains Draft and non-effective;
- no role name in this document confers authority;
- no delegation is implied by authorship, repository permission, work-package assignment, or past
  practice;
- no decision may bypass a higher authority, required review, conflict control, or evidence gate; and
- an absent, expired, conflicted, or ambiguous route fails closed.

The matrix does not create a second constitutional hierarchy. If it conflicts with a ratified
Constitution or a later bounded constitutional interpretation, the Constitution controls and this
asset must be revised through the applicable change process.

The matrix must not introduce a substantive governance action absent from the Governance Authority
Inventory. A new action must first be registered and reviewed as an inventory change, after which
the corresponding matrix route may be changed through the existing process.

## 3. Scope and exclusions

### 3.1 In scope

The matrix routes substantive decisions concerning:

- constitutional adoption, amendment, interpretation, appointment, delegation, succession, and
  revocation;
- authority classification disputes, appeals, dissent, and re-review;
- emergency containment;
- architecture, requirements, ADRs, domain standards, policies, specifications, and workflows;
- technical, operational, security, privacy, safety, legal, and governance risk acceptance;
- security and privacy controls and exceptions;
- conformance claims and profile status;
- release inclusion, currentness, withdrawal, rollback, and final v1.0 ratification;
- deprecation, supersession, archival, removal, and withdrawal; and
- Asset Register identity, metadata, relationships, lifecycle records, and indexes.

### 3.2 Excluded from this asset

This matrix does not:

- amend or interpret the Constitution;
- appoint or personally identify constitutional authorities;
- define the Foundations Reference Architecture;
- define the v1.0 requirements baseline or conformance profiles;
- execute governance or review exercises;
- approve a release, declare conformance, or accept residual risk by itself; or
- replace a decision record, review record, release record, or Asset Register record.

WP-009 owns governance-exercise execution and produces operational evidence. WP-009 does not become
a Primary Decision Authority by executing an exercise.

## 4. Routing invariant and control vocabulary

### 4.1 Required decision fields

Every substantive decision record MUST contain exactly one value for each of these fields:

| Field | Meaning | Cardinality |
|---|---|---:|
| Primary decision class | The single class selected by the classification procedure. | Exactly one |
| Primary Decision Authority | The sole authority permitted to approve, reject, defer, or make the substantive decision. | Exactly one |
| Required Reviewers | Authorities that independently examine the decision. | One or more when required by the matrix |
| Required Consultees | Authorities that must provide input but do not approve the decision. | Zero or more |
| Evidence Providers | Owners or authorities that produce the required evidence. | One or more |
| Records Custodian | The role that registers and preserves the decision record. | Exactly one |
| Appeal Authority | The sole authority for an appeal of the decision. A terminal appeal record instead records `No further appeal under the applicable route.` | Exactly one authority or one terminal condition before approval |

Supporting classes are permitted only when they provide a defined prerequisite, review, consultation,
or evidence contribution. They do not create additional approval rights.

### 4.2 Prohibited approval patterns

- Two authorities MUST NOT approve the same substantive decision in parallel.
- A Required Reviewer or Required Consultee MUST NOT be treated as an additional approver.
- A Records Custodian MUST NOT approve substantive content merely by registering it.
- WP-009 MUST NOT approve the governance or review exercise it executes.
- Release Authority MUST NOT convert a conformance recommendation into a conformance approval.
- A delegation MUST NOT create a second Primary Decision Authority for an active decision.

## 5. Deterministic decision-classification procedure

Classification is based on the requested outcome, not the file type, author, affected team, or
directory. A single proposal containing multiple substantive outcomes MUST be decomposed into linked
decision records before approval. Each resulting record receives its own Primary Decision Authority.

### 5.1 Classification steps

1. **Identify the requested effect.** Record the exact outcome sought, affected assets, requested
   lifecycle transition, risk, urgency, and whether the outcome changes authority or obligations.
2. **Decompose compound proposals.** Separate release, conformance, risk, security, privacy,
   architecture, requirements, and retirement outcomes into linked decisions when more than one
   substantive effect is requested.
3. **Check for an appeal.** If the requested effect challenges, stays, varies, remands, overturns, or
   reopens an existing decision or review, classify it as an Appeal or Re-review decision. A later
   amendment requested by the appeal is a separate linked constitutional or domain decision.
4. **Check for emergency containment.** If an immediate and material threat requires temporary
   containment, classify the containment action as Emergency. The underlying permanent change is a
   separate later decision.
5. **Check constitutional effect.** If the outcome changes the meaning, obligation, authority,
   limitation, or precedence of the Constitution, classify it as Constitutional.
6. **Check authority administration.** If the outcome appoints, removes, delegates, succeeds, or
   revokes an authority, classify it as Governance Authority.
7. **Check release effect.** If the requested effect makes an asset set Current, Planned, Legacy,
   Removed, withdrawn, rolled back, or effective for a release, classify it as Release. A conformance
   claim inside the release is supporting evidence or a separate linked Conformance decision.
8. **Check residual-risk effect.** If the requested effect accepts, rejects, transfers, or time-bounds
   residual risk, classify it as Risk Acceptance. A security or privacy control may be a supporting
   decision, but it is not a second approval of the risk decision.
9. **Check specialist-control effect.** If the requested effect creates, changes, excepts, withdraws,
   or contains a security or privacy control, classify it as Security or Privacy respectively.
10. **Check conformance effect.** If the requested effect establishes, suspends, revokes, or changes
    a bounded claim against a named profile without changing release status, classify it as Conformance.
11. **Check retirement effect.** If the requested effect deprecates, supersedes, archives, removes, or
    withdraws an asset, classify it as Deprecation and Retirement. The current registered asset class
    selects the Primary Decision Authority for the substantive retirement decision.
12. **Check record-only effect.** If the change affects only identity, metadata, relationship, index,
    or location information and does not change substantive meaning, classify it as Records.
13. **Check architecture effect.** If the outcome changes system structure, boundary, interface,
    dependency, quality constraint, or architectural exception, classify it as Architecture.
14. **Check requirements effect.** If the outcome changes a normative obligation, acceptance
    condition, priority, or requirement baseline without changing constitutional meaning, classify it
    as Requirements.
15. **Check durable decision effect.** If the outcome is a consequential decision that does not match
    a higher-priority class above, classify it as ADR and Engineering Decision.
16. **Check domain rule effect.** If the outcome establishes or changes a domain standard, policy,
    specification, or workflow without matching a higher-priority class, classify it as Domain Rule.
17. **Reject unclassifiable work.** If no class applies, the proposal is not admitted as substantive
    governance work. The Records Custodian records it as blocked and routes a classification dispute
    under Section 5.2.

The first matching step is the primary class. Supporting classes are recorded only after the primary
class has been selected.

### 5.2 Classification disputes and deadlock

An unresolved classification or authority conflict is itself a Governance Authority decision. Its
Primary Decision Authority is the Constitutional Authority exercised by the TSC, limited to resolving
the route and authority boundary rather than deciding the underlying technical merits.

If the TSC cannot lawfully act, the underlying decision remains Blocked. No authority may self-select
as a substitute Primary Decision Authority. A new authority or classification decision must be
recorded when lawful authority is restored.

If a Primary Decision Authority reaches a tie, loses quorum, becomes conflicted, or cannot decide
within its mandate, the original decision remains Blocked and is not transferred automatically. An
appeal, re-review, or classification-dispute record is created according to the applicable row in
Section 6.

## 6. Primary Decision Matrix

The following table defines the sole primary route for each substantive decision class. Conditional
wording selects one authority using the classification procedure; it never authorises parallel
approval.

| Decision class | Primary Decision Authority | Required Reviewers | Required Consultees | Evidence Providers | Records Custodian | Appeal Authority |
|---|---|---|---|---|---|---|
| Constitutional adoption, amendment, or permanent interpretation | Constitutional Authority exercised by the TSC under AIOS-0001 §§018 and 030 | Independent Review Authority with constitutional scope | Architecture Authority; Requirements Authority; affected Risk, Security, Privacy, and Release Authorities | Proposer; Independent Review Authority; WP-009 for required exercise evidence; Register Custodian for traceability | Records and Asset Register Custodian | Non-conflicted TSC members after independent review |
| TSC appointment, removal, delegation, succession, or revocation | Constitutional Authority exercised by the TSC under AIOS-0001 §018 | Independent Review Authority for material or disputed appointment and delegation decisions | Affected authority; Governance Authority; Risk, Security, or Privacy Authority where the delegation scope requires it | Proposer; appointee or delegate; conflict disclosures; TSC decision recorder; Register Custodian | Records and Asset Register Custodian | Non-conflicted TSC members after independent review |
| Authority or classification dispute | Constitutional Authority exercised by the TSC under AIOS-0001 §§018 and 030 | Independent Review Authority | Affected Primary Decision Authorities; Architecture Authority; Register Custodian | Disputing parties; original proposal; classification evidence; affected authorities | Records and Asset Register Custodian | Non-conflicted TSC members after independent review |
| Appeal or re-review of a constitutional or TSC decision | Constitutional Authority exercised by non-conflicted TSC members after independent review | Independent Review Authority | Affected authority, owner, and specialist authorities | Original decision owner; appellant; Independent Review Authority; Register Custodian | Records and Asset Register Custodian | No further appeal after the non-conflicted TSC review route under AIOS-0001 |
| Appeal or re-review of a delegated decision | Independent Appeal Authority named in the effective TSC delegation | Independent Review Authority independent of the original decision | Original Primary Decision Authority; affected owner; specialist authority for the decision class | Appellant; original decision owner; Independent Review Authority; Register Custodian | Records and Asset Register Custodian | Non-conflicted TSC members after independent review; final for the appeal under this matrix |
| Emergency containment | The single Emergency Authority named in the activation record: either the TSC or one explicitly delegated Security, Privacy, Risk, or Release Authority | Independent Review Authority for retrospective review | Affected Security, Privacy, Risk, Release, Architecture, and Operations authorities identified by the threat scope | Activating authority; threat or incident owner; affected specialist authorities; review owner | Records and Asset Register Custodian | Non-conflicted TSC members after retrospective independent review |
| Bounded residual-risk acceptance | Risk Authority named in the effective delegation | Independent Review Authority for material risk | Architecture Authority; Requirements Authority; affected Security, Privacy, Safety, Legal, or Operations Authority | Risk owner; control owners; evaluators; affected domain owner | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Critical constitutional, governance, security, privacy, safety, or reserved risk acceptance | Constitutional Authority exercised by the TSC under AIOS-0001 §018 | Independent Review Authority with relevant scope | Risk Authority; affected specialist and Architecture Authorities | Risk owner; control owners; independent reviewers; affected authority; Register Custodian | Records and Asset Register Custodian | Non-conflicted TSC members after independent review |
| Security control or security exception | Security Authority named in the effective delegation | Independent Review Authority for material or disputed security decisions | Risk Authority; Privacy Authority; Architecture Authority; Release Authority when release scope is affected | Security owner; threat modeller; control owner; test or evaluation owner | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Privacy control, data-use, retention, or privacy exception | Privacy Authority named in the effective delegation | Independent Review Authority for material or disputed privacy decisions | Risk Authority; Security Authority; Legal Authority where required; Architecture Authority when boundary is affected | Privacy owner; data owner; impact assessor; control and evaluation owners | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Architecture boundary, interface, dependency, or architecture decision | Architecture Authority named in the effective delegation | Architecture Review Authority; Independent Review Authority for material or cross-domain decisions | Requirements Authority; Risk Authority; Security and Privacy Authorities; Release Authority when release scope is affected | Architecture owner; requirements owner; evaluators; affected domain owners | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Requirements baseline or requirement change | Requirements Authority named in the effective delegation | Requirements Review Authority; Architecture Review Authority when architecture scope is affected | Architecture Authority; Risk Authority; Security and Privacy Authorities; Release Authority when release scope is affected | Requirements owner; stakeholders; verification and validation owners | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| ADR or consequential engineering decision not covered by a higher-priority class | ADR Authority named in the effective delegation | Independent Review Authority for high-risk, cross-domain, authority, security, privacy, compatibility, or irreversible decisions | Architecture Authority; Requirements Authority; Risk Authority; affected specialist and Release Authorities | Decision owner; alternatives analyst; evidence owner; affected asset owners | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Domain standard, policy, specification, or workflow not covered by a higher-priority class | Domain Authority named in the effective delegation | Domain Review Authority; Independent Review Authority when high-risk or release-critical | Architecture Authority; Requirements Authority; Risk Authority; affected specialist and Release Authorities | Domain owner; requirements owner; test or evaluation owner; affected maintainers | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Conformance claim, profile status, suspension, or revocation without a release-state change | Conformance Authority named in the effective delegation | Conformance Review Authority; Independent Review Authority for material or disputed claims | Architecture Authority; Requirements Authority; Security and Privacy Authorities; Release Authority for release impact | Conformance owner; profile evidence owners; test and evaluation owners; exception owner | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Release inclusion, currentness, withdrawal, rollback, or support boundary | Release Authority named in the effective delegation | Independent Release Review Authority | Architecture Authority; Requirements Authority; Risk Authority; Security Authority; Privacy Authority; Conformance Authority; Operations Authority | Release owner; asset owners; review owners; test, evaluation, conformance, risk, and operations evidence owners | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Final AIOS v1.0 ratification | Constitutional Authority exercised by the TSC under AIOS-0001 §018 | Independent constitutional and release reviews | Architecture Authority; Requirements Authority; Risk, Security, Privacy, Conformance, Release, and Operations Authorities | WP-010 release rehearsal; WP-009 governance evidence; Release Authority; all required review and risk owners | Records and Asset Register Custodian | Non-conflicted TSC members after independent review |
| Deprecation, supersession, archival, removal, or withdrawal | The Primary Decision Authority selected by the registered substantive class of the affected asset | Review Authority for the affected class; Independent Review Authority when material or disputed | Release Authority; Risk, Security, Privacy, Operations, and Architecture Authorities when their boundaries are affected | Current asset owner; successor owner; migration and operations owners; risk and impact assessors | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |
| Asset identity, metadata, relationship, location, or index change with no substantive meaning change | Records and Asset Register Custodian | Register Integrity Review Authority | Asset Maintainer; current Primary Decision Authority when release or authority metadata is affected | Asset owner; Register Custodian; integrity checker | Records and Asset Register Custodian | Independent Appeal Authority named in the effective TSC delegation |

Governance and review exercise execution is not a substantive decision class. WP-009 is the sole
execution owner for the exercise, while the scenario's Primary Decision Authority remains the sole
decision-maker. Exercise evidence is recorded by the Records Custodian.

### Pattern routing models

The following reusable models implement the remaining partial Inventory actions. A pattern is a
routing procedure, not an additional authority. It selects exactly one existing Matrix decision
class and Primary Decision Authority for each substantive decision record. Programme, review, and
execution owners provide evidence or perform controlled work; they do not become parallel approvers.

#### GP-01 — Delegation Governance

**Affected actions:** G-09 and G-13.  
**Primary route:** M-02, with Constitutional Authority exercised by the TSC as Primary Decision
Authority.  
**Classification:** Confirmation, replacement, renewal, revocation, termination, or material delegation change
is a new M-02 decision. Expiry is automatic at the recorded date or condition and is recorded by the
Records Custodian. Renewal is never implicit and must be a new M-02 decision.  
**Evidence:** Delegation basis, scope, risk and lifecycle boundary, exclusions, delegate acceptance,
conflicts, effective date, expiry or review date, revocation conditions, and required exercise
evidence.  
**Review and appeal:** Independent review for material or disputed decisions; non-conflicted TSC
members after independent review.  
**Fail-closed rule:** Missing, expired, conflicted, or incomplete delegation evidence blocks the
decision and cannot be cured by continued practice.

#### GP-02 — Emergency Governance

**Affected action:** G-18. The G-20 controlled deferral consumes this model's terminal-evidence
branch without becoming a new routing pattern. G-19 remains outside GP-02 as a controlled
constitutional deferral.  
**Primary route:** M-06.  
**Classification:** Emergency activation and containment use the single Emergency Authority named in
the activation record. Emergency rollback, withdrawal, temporary suspension, and isolation remain
reversible M-06 containment actions; they may record release implications but do not approve a
release, withdraw a release permanently, declare conformance, or alter constitutional release state.
Confirmation, terminal suspension, or termination after review uses the Constitutional Authority
exercised by the TSC as the sole Primary Decision Authority. Automatic expiry occurs at the recorded
expiry unless the separate constitutional G-19 renewal route is approved. GP-02 does not implement
G-19, and the Emergency Authority cannot renew itself. A durable release-state transition is a
separate M-16 decision.  
**Evidence:** Trigger, threat scope, activating authority, permitted action, notifications, review
record, expiry, terminal state, and downstream release impact.  
**Review and appeal:** Retrospective independent review; non-conflicted TSC members for the terminal
constitutional decision.  
**Fail-closed rule:** Absent terminal evidence, the emergency remains blocked from confirmation or
continuation. Absent a valid G-19 renewal before expiry, it expires automatically. No emergency route
can amend the Constitution, renew itself, declare conformance, or ratify a release.

#### GP-03 — Constitutional Governance

**Affected actions:** G-21, G-22, and G-23.  
**Primary routes:** M-01 for constitutional classification, approval, effective-date effect, and
constitutional review disposition; M-19 only for post-approval record publication or metadata; M-04
only when a separate appeal or re-review is explicitly requested.  
**Classification:** The amendment class is recorded before review and confirmed by the Constitutional
Authority; a disputed classification routes to M-03. A substantive publication or effective-date
change returns to M-01. A record-only publication is M-19. Review disposition that changes or
clarifies constitutional meaning is M-01; review challenge is M-04.  
**Evidence:** Current provision, proposed change, class, review findings, thresholds, quorum,
conflicts, vote, dissent, effective date, publication record, and traceability update.  
**Review and appeal:** Independent constitutional review; non-conflicted TSC members after review.
Bootstrap Validation remains outside this model.  
**Fail-closed rule:** A lower amendment class cannot reduce the required threshold, and an unclassified
or disputed proposal cannot become effective.

#### GP-04 — Conformance Governance

**Affected action:** G-31.  
**Primary route:** M-15 for the conformance exception.  
**Classification:** The Conformance Authority decides whether the bounded exception is valid against
the named profile. If reserved or Critical risk is created, M-08 is a separate prerequisite decision;
it is not a second approval of the conformance exception. A release effect remains M-16 and consumes
the current conformance disposition.  
**Evidence:** Profile, claim scope, exception reason, controls, residual risk, expiry, reassessment,
test evidence, and release impact.  
**Review and appeal:** Conformance review and independent challenge; Independent Appeal Authority
under the effective delegation.  
**Fail-closed rule:** No exception can waive a constitutional requirement or support a release while
the required conformance or risk disposition is absent, expired, suspended, or revoked.

#### GP-05 — Release Governance

**Affected action:** G-36.  
**Primary route:** M-16 with Release Authority as the sole Primary Decision Authority.  
**Classification:** A time-bound release waiver is valid only within the release scope and expiry
record. Conformance M-15 and reserved-risk M-08 decisions are prerequisites when applicable. A
constitutional effect routes to M-01; final v1.0 ratification remains G-37/M-17.  
**Evidence:** Release identity, waiver scope, reason, alternatives, conformance disposition, risk
decision, controls, expiry, rollback, withdrawal, and review record.  
**Review and appeal:** Independent Release Review Authority; Independent Appeal Authority under the
effective delegation.  
**Fail-closed rule:** A waiver cannot release a blocked version, replace conformance, waive
constitutional authority, or become permanent through expiry omission.

#### GP-06 — Programme Governance

**Affected actions:** G-46, G-47, and G-53.  
**Primary route:** Programme context never creates a parallel approval authority. G0 and G1 status
records use M-19; G2 review evidence is recorded without substituting for substantive approval; G3
acceptance and G4-G5 baseline or release effects are classified by requested effect. Architecture,
requirements, domain, conformance, release, and record-only effects use M-11, M-12, M-14, M-15, M-16, and M-19
respectively. A consequential programme decision with no higher-priority effect uses the existing
residual M-13 route.  
**Evidence:** Gate criteria, work-package scope, dependencies, findings, evidence, owner, status,
acceptance conditions, affected assets, and release impact. The programme owner supplies evidence and
recommendations but is not a parallel approver.  
**Review and appeal:** The reviewer and appeal route are inherited from the selected substantive
class.  
**Fail-closed rule:** A milestone or work-package label cannot change authority, release state, or
asset status without the corresponding substantive route and evidence.

#### GP-07 — Architecture and Lifecycle Governance

**Affected actions:** G-38, G-49, and G-50.  
**Primary routes:** M-18 for substantive lifecycle transition, M-19 for record-only transition,
M-11 for architecture or migration effect, M-16 for release effect, and M-01 where Framework change
affects constitutional authority or precedence.  
**Classification:** The requested effect is recorded before approval. Only one of these routes is
selected; supporting architecture, release, records, and migration authorities cannot co-approve the
same decision. Compatibility and migration do not select M-16 unless release state changes.  
**Evidence:** Affected architecture, compatibility dimensions, migration, dependencies, lifecycle
state, release impact, constitutional precedence, and rollback or successor record.  
**Review and appeal:** Architecture or release review according to the selected route, with
independent review for material changes.  
**Fail-closed rule:** Unresolved precedence, undefined effect, or missing migration evidence blocks
the decision.

#### GP-08 — Operational Governance

**Affected action:** G-59.  
**Primary routes:** M-06 for emergency containment, M-16 for release or support effect, M-18 for
substantive lifecycle withdrawal or transition, and M-13 as the residual route for a non-emergency,
non-release, non-lifecycle consequential operational decision.  
**Classification:** Operations is context, not a competing authority class. The requested effect
selects one route before review. Operations owners provide evidence and execute approved recovery or
continuity work; they do not approve outside an explicit delegated route.  
**Evidence:** Operational scope, continuity or recovery objective, dependencies, risk, authority,
rollback, support impact, and review or expiry.  
**Review and appeal:** Inherited from the selected primary route.  
**Fail-closed rule:** An undefined operational effect, missing authority, or unsupported recovery
claim remains blocked.

These patterns are reusable routing controls. They do not create new authorities, decision classes,
work packages, or constitutional powers. Conditional routes select exactly one primary route from the
requested effect before approval.

### 6.1 Inventory route manifest

The following manifest provides the bidirectional control link to the normative Governance Authority
Inventory. The existing matrix rows and authorities are unchanged; the manifest identifies the
inventory actions implemented by each row.

| Matrix row | Decision class | Inventory identifiers |
|---|---|---|
| M-01 | Constitutional adoption, amendment, or permanent interpretation | G-05, G-07, G-21, G-22, G-23, G-50 |
| M-02 | TSC appointment, removal, delegation, succession, or revocation | G-08, G-09, G-10, G-11, G-12, G-13, G-14 |
| M-03 | Authority or classification dispute | G-58 |
| M-04 | Appeal or re-review of a constitutional or TSC decision | G-15, G-16, G-23, G-24, G-25 |
| M-05 | Appeal or re-review of a delegated decision | G-15, G-16, G-25 |
| M-06 | Emergency containment | G-17, G-18, G-20, G-55, G-59 |
| M-07 | Bounded residual-risk acceptance | G-26 |
| M-08 | Critical constitutional, governance, security, privacy, safety, or reserved risk acceptance | G-27 |
| M-09 | Security control or security exception | G-28, G-55 |
| M-10 | Privacy control, data-use, retention, or privacy exception | G-29 |
| M-11 | Architecture boundary, interface, dependency, or architecture decision | G-38, G-41, G-46, G-47, G-49, G-50, G-53 |
| M-12 | Requirements baseline or requirement change | G-42, G-46, G-47, G-53 |
| M-13 | ADR or consequential engineering decision | G-43, G-46, G-47, G-53, G-59 |
| M-14 | Domain standard, policy, specification, or workflow | G-44, G-46, G-47, G-53 |
| M-15 | Conformance claim, profile status, suspension, or revocation | G-30, G-31, G-32, G-33, G-46, G-47, G-53, G-56 |
| M-16 | Release inclusion, currentness, withdrawal, rollback, or support boundary | G-34, G-35, G-36, G-46, G-47, G-48, G-49, G-52, G-53, G-56, G-59 |
| M-17 | Final AIOS v1.0 ratification | G-37 |
| M-18 | Deprecation, supersession, archival, removal, or withdrawal | G-38, G-39, G-49, G-59 |
| M-19 | Asset identity, metadata, relationship, location, or index change | G-22, G-38, G-40, G-46, G-47, G-53, G-57, G-58 |

The inventory remains the authoritative source for the action-level routing status. A manifest
entry may represent a conditional pattern route in more than one matrix row; this is not parallel
approval. The classification procedure selects exactly one primary route before approval. A manifest
entry does not convert a deferred, unrouted, excluded, or ambiguous inventory action into an
effective route.

### 6.2 Inventory coverage exceptions

The following inventory identifiers are not represented in the substantive row manifest or require
an explicit exception. They remain visible here so that the matrix cannot be mistaken for a complete
governance inventory. Their dispositions are synchronized with the normative Inventory; this update
does not add a route or make any deferred action effective:

| Inventory identifier | Candidate route or execution path | Current disposition |
|---|---|---|
| G-01 | None | Deferred; bootstrap is a constitutional establishment process under C Section 018; operational evidence remains pending |
| G-02 | None | Deferred; bootstrap appointment is governed under C Section 018; operational evidence remains pending |
| G-03 | None | Deferred; transition is evidence-gated under C Section 018 and is not an ordinary matrix decision |
| G-04 | None | Deferred; founding sunset is automatic and non-extendable under C Section 018 |
| G-06 | None | Deferred; F-01 remains explicitly deferred and no route is implemented here |
| G-19 | None | Deferred; GP-02 does not implement constitutional renewal; absent a valid TSC renewal decision, emergency authority expires automatically |
| G-45 | M-04 or M-05 | Deferred; the substantive review route is complete, while WP-009 execution evidence remains pending |
| G-51 | None | Deferred; TSC finding-disposition route remains scheduled for later WP-002 closure work |
| G-54 | WP-009 execution path; no substantive matrix row by design | Fully routed as a non-substantive execution responsibility; it is not an approval route |
| G-60 | None | Deferred; external and legal ownership evidence remains a prerequisite and no route is implemented here |

These exceptions are coverage findings, not hidden approvals. They must be resolved or remain under
an explicit, evidence-backed deferral before WP-002 can be approved as a complete control plane.

## 7. Cross-domain decisions

Cross-domain work MUST identify one primary requested outcome before review begins.

| Scenario | Primary class and authority | Supporting classes | Rule |
|---|---|---|---|
| Architecture change intended for a future release | Architecture; Architecture Authority | Release, Risk, Security, Privacy, Requirements | Architecture Authority decides the architecture. Release Authority later makes a separate release decision. |
| Release containing an architecture change | Release; Release Authority | Architecture, Requirements, Risk, Security, Privacy, Conformance | Release Authority decides release effect. Supporting authorities provide prerequisites and cannot approve the release in parallel. |
| Security exception requiring residual-risk acceptance | Security; Security Authority | Risk, Privacy, Release | Security Authority decides the control or exception. Risk Authority makes a separate linked risk decision. |
| Residual-risk acceptance for an already-approved control | Risk; Risk Authority | Security or Privacy, Release | Risk Authority decides acceptance. Specialist authorities provide evidence; they do not co-approve risk. |
| Conformance claim included in a release | Release for the release effect; Release Authority | Conformance, Architecture, Requirements, Security, Privacy | Conformance disposition is a prerequisite. A release cannot override a suspended or revoked claim. |
| Requirement change that affects architecture | Requirements; Requirements Authority | Architecture, Risk, Release | Requirements Authority decides the requirement. Architecture Authority makes a separate decision only if architecture itself changes. |
| Deprecation of an architecture asset | Architecture; Architecture Authority | Release, Operations, Risk, Register | Architecture Authority decides substantive deprecation; Release and Register roles record downstream effects. |

If a proposal contains two outcomes in one row, it MUST be decomposed into linked decision records.
The records may share evidence, but each has exactly one Primary Decision Authority.

## 8. Delegation controls

Delegation is itself a Governance Authority decision and follows the `TSC appointment, removal,
delegation, succession, or revocation` row in Section 6.

Every delegation MUST record:

- delegating authority and constitutional or delegated basis;
- one delegate and accountable contact;
- one or more decision classes, never an unbounded “all decisions” scope;
- asset, domain, risk, and lifecycle boundary;
- exclusions and reserved decisions;
- required reviewers, consultees, evidence providers, and Records Custodian;
- effective date, expiry date or review date, and revocation conditions;
- appeal authority; and
- whether sub-delegation is permitted.

Delegation does not create permanent authority. Expiry is not automatically renewed. Any renewal is a
new Governance Authority decision with a new record, review, effective date, and expiry. Non-delegable
powers in AIOS-0001 §018 remain reserved, including constitutional amendment, final constitutional
interpretation, TSC appointment or removal, renewal of emergency authority beyond constitutional
expiry, and final AIOS v1.0 ratification.

## 9. Evidence, lifecycle, and records

Every substantive decision MUST record:

1. decision identifier, asset identifiers, versions, branch or release, and scope;
2. requested outcome and primary classification test that matched;
3. exactly one Primary Decision Authority and its effective appointment or delegation;
4. Required Reviewers, Required Consultees, Evidence Providers, Records Custodian, and Appeal
   Authority;
5. conflicts, recusals, quorum, threshold, dissent, and abstentions;
6. objective, constraints, assumptions, alternatives, inaction option, and rationale;
7. evidence sources, provenance, limitations, and unresolved uncertainty;
8. risks, controls, residual exposure, monitoring, expiry, and review date;
9. decision, conditions, effective date, support boundary, and rollback or reversal path;
10. supporting classes and linked decisions, with no supporting approval recorded as a second approval;
11. appeal route, permitted remedy, re-review trigger, closure owner, and finality status;
12. if the decision or appeal changes release state, the exact affected release identifier, prior and
    new release state, and authority for that transition; and
13. version and integrity reference when the decision is released.

Lifecycle rules remain those of [AIOS-0000A §005](../architecture/AIOS-0000A-architecture-framework.md)
and [AIOS-0002 §§6 and 12–13](../register/AIOS-0002-engineering-asset-register.md). Registration,
review, approval, release, deprecation, supersession, archival, and removal are separate transitions.
The Records Custodian records each transition but cannot approve substantive content.

## 10. Deadlock, appeal, and emergency controls

### 10.1 Deadlock

A deadlock never transfers approval authority automatically. The decision remains Blocked. The owner
must create either an Appeal or Re-review record or an Authority or Classification Dispute record.
The dispute is routed to the single authority defined in Section 6. Work may continue only on
non-substantive preservation or containment actions that have their own valid route.

### 10.2 Appeal

The original Primary Decision Authority MUST NOT be the Appeal Authority for the same decision. A
non-conflicted participant is not sufficient if independence is not established. An appeal authority
must be named in the effective delegation before the original decision becomes Approved, unless the
Constitution assigns the route to non-conflicted TSC members.

An appeal record MUST state the appealed decision, the grounds and scope of appeal, the independent
review evidence, the permitted remedy, the effective date, the closure owner, and whether the route is
final. The Appeal Authority is the sole Primary Decision Authority for the appeal.

Within the appealed decision's scope and constitutional boundary, the Appeal Authority may affirm,
vary, remand, suspend, withdraw, roll back, or restore the appealed decision. A remedy that creates a
new substantive outcome outside that scope is a separate linked decision classified under Section 5.

For an appeal of a release decision, the Appeal Authority is the final authority for the appealed
release-state transition. The Release Authority remains a required consultee for manifest, operational,
and record updates but MUST NOT provide a parallel approval. The appeal record MUST identify the prior
and new release state and the exact release record affected.

The non-conflicted TSC route after independent review is final for constitutional and TSC appeals under
this matrix. The record MUST state `No further appeal under the applicable route.` A further appeal
cannot recursively select the same route. A new constitutional or substantive decision is classified
separately and is not an appeal of the exhausted decision.

### 10.3 Emergency

Emergency containment uses exactly one Emergency Authority named in the activation record. The
activation record must identify whether the TSC or one delegated specialist authority is acting.
Temporary rollback, withdrawal, suspension, and isolation remain M-06 containment actions and may
record release implications without changing durable release state. A durable release-state change
is a separate M-16 decision. Constitutional renewal is exclusively G-19 and requires the TSC as
Primary Decision Authority; the Emergency Authority cannot renew itself.
Emergency action remains limited, temporary, reviewable, and subordinate to AIOS-0001 §018. It cannot
amend the Constitution, create permanent authority, declare conformance, or ratify a release.

## 11. Release and conformance gate

When a release makes a conformance claim or an applicable profile is required, the Release Authority
MUST have a valid Conformance disposition for the exact profile, version, scope, and evidence set.

- A suspended, expired, revoked, or unsupported claim blocks the affected release claim.
- If conformance is genuinely not applicable, the release record MUST state why and identify the
  applicable alternative acceptance basis.
- Release Authority cannot convert a conformance recommendation into conformance approval.
- Release eligibility and conformance status remain separate decisions with separate Primary Decision
  Authorities.

### 11.1 Release-state effect of an appeal

An appeal of a release decision remains classified as Appeal under Section 5.1 step 3, even when its
remedy changes the release state. The Appeal Authority is the sole and final authority for that
appealed transition within the original release decision's scope.

The Release Authority records and operationalizes the effective appeal outcome but does not reapprove
it. If the remedy adds assets, changes release scope, or creates a new release beyond the appealed
decision, the additional effect MUST be decomposed into a separate Release decision with Release
Authority as its Primary Decision Authority.

An appeal cannot ratify AIOS v1.0 or exercise a constitutional power reserved to the TSC.

## 12. Traceability and downstream use

| Source or consumer | Relationship | Use |
|---|---|---|
| [AIOS-GOV-CORE-000002 Governance Authority Inventory](AIOS-GOV-CORE-000002-governance-authority-inventory.md) | Governing specification | Defines the normalized governance action set; this matrix implements its decision routes and records unresolved coverage. |
| [AIOS-0001 Constitution](AIOS-0001-constitution.md) | Governed by | Supplies constitutional authority, reserved powers, thresholds, precedence, conflict, appeal, emergency, and amendment rules. |
| [AIOS-0000A Architecture Framework](../architecture/AIOS-0000A-architecture-framework.md) | Derived from | Supplies lifecycle, reviews, gates, risk, conformance, and the requirement for a governance matrix. |
| [AIOS-0002 Engineering Asset Register](../register/AIOS-0002-engineering-asset-register.md) | Depends on | Supplies identity, metadata, ownership, relationship, lifecycle, and release-state semantics. |
| [AIOS-TSC-0001 Resolution](AIOS-TSC-0001-resolution-rev-0002.md) | Derived from | Provides accepted direction for operationalising authority without rewriting historical records. |
| [AIOS-REV-0002 Release Readiness Assessment](../reviews/AIOS-REV-0002-release-readiness-assessment.md) | Addresses | Provides the release-readiness evidence that identified the need for an operational authority model. |
| [AIOS-PROGRAM-0001 WP-001 and WP-009](../operations/AIOS-PROGRAM-0001-foundations-delivery-plan.md) | Depends on / supports | Consumes WP-001 constitutional authority and defines the evidence route for WP-009 exercises. |
| WP-003 through WP-011 | Supports | Provides a single route for downstream architecture, requirements, traceability, conformance, evidence, governance exercise, release, and ratification decisions. |

## 13. Risks and implementation status

| Risk or blocker | Consequence | Treatment |
|---|---|---|
| The matrix and Governance Authority Inventory diverge. | An action could be routed without normative provenance, or an authorized action could be missed. | Require the inventory identifier manifest and bidirectional coverage check before approval; add new actions to the inventory first. |
| WP-001 constitutional baseline is approved, but bootstrap authority is not operationally transitioned. | No governance route is currently effective. | Keep this asset Draft and fail closed until the constitutional bootstrap evidence and applicable authority conditions exist. |
| Register Custodian and delegated authority holders are unassigned. | No delegation or registration record can become operational. | Require appointment or delegation evidence before approval. |
| Supporting authorities are mistaken for co-approvers. | Parallel approval and deadlock can recur. | Enforce the cardinality fields and no-parallel-approval rule. |
| A compound proposal is not decomposed. | One decision could acquire multiple primary routes. | Make decomposition a mandatory classification step. |
| A matrix rule diverges from the Constitution. | Governance drift and invalid decisions. | Constitution remains normative; material divergence requires review and revision. |

This version is a WP-002 implementation submitted for Independent Review. It is not an approval,
delegation, governance-exercise, release, conformance, risk-acceptance, or constitutional record.

## 14. WP-002 acceptance criteria

WP-002 is ready for Independent Review when:

1. every substantive decision record can contain exactly one Primary Decision Authority;
2. every decision class defines Required Reviewers, Required Consultees, Evidence Providers, Records
   Custodian, and Appeal Authority;
3. the classification procedure selects one primary class before supporting classes are added;
4. compound and cross-domain decisions are decomposed or assigned one primary outcome;
5. parallel independent approval of the same substantive decision is prohibited;
6. deadlock, appeal finality, delegation, emergency, release-state effects, and conformance routes are
   deterministic;
7. the matrix does not create or delegate constitutional authority;
8. WP-009 remains an execution owner and not a decision authority;
9. the programme dependency does not require WP-009 evidence before WP-002 can reach review-ready
   state; and
10. all previous review findings have traceable resolution through this routing model;
11. every matrix row has one or more Governance Authority Inventory identifiers;
12. every inventory action is fully routed or has an approved deferred disposition before matrix
    approval; and
13. the inventory-to-matrix coverage calculation has no orphan route or unacknowledged action.

## 15. Change history

| Version | Date | Change | Authority or evidence |
|---|---|---|---|
| 0.1.0 | 2026-08-08 | Initial operational authority and decision matrix. | WP-002 implementation; Independent Review findings. |
| 0.2.0 | 2026-08-08 | Redesigned around exactly one Primary Decision Authority, deterministic classification, explicit control roles, single appeal routing, no-parallel approval, release/conformance separation, and deadlock handling. | WP002-IR-001 through WP002-IR-007 resolution implementation; pending re-review. |
| 0.3.0 | 2026-08-08 | Defined appeal remedies and exhaustion, assigned final authority for appealed release-state transitions, and prohibited recursive or parallel release approval. | WP-002 Independent Re-Review findings resolution; pending re-review. |
| 0.4.0 | 2026-08-08 | Refactored the matrix as the derived implementation of the Governance Authority Inventory and added a bidirectional inventory-to-route manifest. No decision classes or authority routes were added. | WP-002 Governance Coverage Analysis and Architecture Refactoring; pending Independent Review. |
| 0.5.0 | 2026-08-08 | Synchronized coverage exception dispositions with the approved WP-001 constitutional bootstrap boundary and the Inventory's controlled deferrals. No decision classes or authority routes were added. | WP-001 Constitutional Baseline Freeze Record; WP-002 synchronization. |
| 0.6.0 | 2026-08-08 | Resolved G-52 by limiting it to release-state effect through M-16; final AIOS v1.0 ratification remains G-37 through M-17. No authority or decision class was added. | G-52 root-cause resolution; Inventory and Matrix traceability update. |
| 0.7.0 | 2026-08-08 | Added reusable delegation, emergency, constitutional, conformance, release, programme, architecture/lifecycle, and operational routing patterns; completed conditional traceability for the remaining WP-002 actions without adding authorities or decision classes. | WP-002 Pattern-Driven Governance Closure. |
| 0.8.0 | 2026-08-08 | Clarified GP-02 boundaries for automatic expiry, deferred constitutional renewal, reversible emergency rollback or withdrawal, and durable M-16 release-state transitions. No authority or decision class was added. | WP-002 F-01/F-02 Emergency Governance Boundary Clarification. |

## 16. References

- [AIOS-0001 — AI Operating System Constitution](AIOS-0001-constitution.md)
- [AIOS-GOV-CORE-000002 — Governance Authority Inventory](AIOS-GOV-CORE-000002-governance-authority-inventory.md)
- [AIOS-0000A — Architecture Framework Specification](../architecture/AIOS-0000A-architecture-framework.md)
- [AIOS-0002 — Engineering Asset Register & Master Index](../register/AIOS-0002-engineering-asset-register.md)
- [AIOS-PROGRAM-0001 — Foundations Delivery Plan](../operations/AIOS-PROGRAM-0001-foundations-delivery-plan.md)
- [AIOS-TSC-0001 — Resolution of Release Readiness Review REV-0002](AIOS-TSC-0001-resolution-rev-0002.md)
- [AIOS-REV-0002 — Release Readiness Assessment](../reviews/AIOS-REV-0002-release-readiness-assessment.md)

**Validation status:** Draft for Independent Review.  
**Effective authority:** None until the required review, registration, and approval evidence exists.
