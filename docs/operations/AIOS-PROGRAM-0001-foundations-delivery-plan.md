# AIOS-PROGRAM-0001 — Foundations Delivery Plan

**Document type:** Controlled Engineering Programme Plan  
**Document status:** Draft for Programme and Technical Steering Committee Review  
**Document version:** 0.1.0  
**Programme status:** In Progress
**Programme target:** AIOS v1.0 Governed Engineering Standard  
**Current intermediate baseline:** AIOS v0.1.0 Foundations — NOT READY  
**WP-001 baseline status:** Approved; constitutional baseline frozen 2026-08-08  
**WP-002 status:** Approved for baseline control; Authority & Decision Matrix v0.8.0 and Governance Authority Inventory v0.4.0 accepted; operational effectiveness remains gated by registration, constitutional bootstrap, and downstream evidence
**Registration status:** Registered for programme control  
**Normative status:** Controlled programme plan; non-normative and subordinate to approved authority  
**Lifecycle state:** Registered / In Progress / Future / v0.1.0 not ready  
**Owning role:** Technical Steering Committee  
**Reviewing role:** Independent Review Authority  
**Records custodian:** Records and Asset Register Custodian  
**Approval authority:** Technical Steering Committee  
**Dependencies:** AIOS-TSC-0001; AIOS-GOV-CORE-000003; AIOS-GOV-CORE-000001; AIOS-GOV-CORE-000002; AIOS-0002  
**Traceability:** WP-001 through WP-011; programme critical path; release and ratification evidence  
**Authority:** Subordinate to the AIOS Constitution, Operating Charter, Architecture Framework, Engineering Asset Register, and formal TSC decisions

## 1. Purpose

This document is the single operational view of the work required to move AIOS from a draft
engineering framework to a governed engineering standard.

It orchestrates approved work. It does not define constitutional principles, replace the Architecture
Framework, create release authority, or establish conformance by itself.

The plan provides:

- the bounded work package set;
- the dependency order;
- programme milestones;
- completion evidence;
- exit and acceptance criteria;
- risk and change controls; and
- the evidence required before AIOS v1.0 can be ratified.

**Programme principle.** Completion is demonstrated by evidence and an authorised decision, not by
the presence of additional documents.

## 2. Scope

### 2.1 In scope

This programme covers the engineering work required to establish:

- constitutional authority;
- governance authority and decision rights;
- the bounded Foundations Reference Architecture;
- a v1.0 Foundations requirements baseline;
- the populated Engineering Asset Register;
- bidirectional traceability;
- bounded conformance profiles and claims;
- the minimum engineering evidence model;
- exercised review and governance processes;
- a reproducible release rehearsal; and
- final v1.0 ratification.

### 2.2 Out of scope

This programme does not create:

- runtime software;
- model, provider, or language implementations;
- physical-action certification;
- a universal ontology;
- autonomous authority for models or agents;
- federated registers;
- cryptographic provenance infrastructure;
- advanced graph tooling;
- popularity, marketing, or community-growth programmes; or
- automation that substitutes for adopted governance semantics.

The deferred and excluded work is recorded in Section 18.

## 3. Relationship to Existing Authority

This plan is a programme-management artifact. It is not a new constitutional, governance, or
architecture authority.

| Existing authority | Programme relationship |
|---|---|
| [AIOS-0000 Operating Charter](../governance/AIOS-0000-operating-charter.md) | Provides purpose, operating philosophy, scope orientation, and document relationships. |
| [AIOS-0001 Constitution](../governance/AIOS-0001-constitution.md) | Provides principles, invariants, amendment boundaries, human oversight, security, privacy, and governance intent. |
| [AIOS-0000A Architecture Framework](../architecture/AIOS-0000A-architecture-framework.md) | Owns lifecycle, requirements, traceability, reviews, risk, conformance, gates, change, and engineering work packages. |
| [AIOS-0002 Engineering Asset Register](../register/AIOS-0002-engineering-asset-register.md) | Owns asset identity, metadata, relationships, ownership, release membership, indexes, and history. |
| [AIOS-REV-0002 Release Readiness Assessment](../reviews/AIOS-REV-0002-release-readiness-assessment.md) | Provides the integrated findings and release blockers that initiated the programme. |
| [AIOS-ARCH-0001 Baseline Consolidation Review](../reviews/AIOS-ARCH-0001-baseline-consolidation-review.md) | Provides the document relationship, authority, lifecycle, and cohesion findings. |
| [AIOS-TSC-0001 Resolution](../governance/AIOS-TSC-0001-resolution-rev-0002.md) | Provides the accepted findings, required outcomes, priorities, authorized Reference Architecture work, and current NOT READY decision. |
| [AIOS-REL-0001 Repository Information Architecture](../architecture/AIOS-REL-0001-repository-information-architecture-release-packaging.md) | Defines repository placement and release-packaging boundaries. |

The repository hardening audit, Internal Engineering-System Assessment, and Architectural Dependency
Analysis are programme inputs. They are treated as prior assessment outputs and do not gain authority
over the documents listed above.

**No supersession rule.** This plan does not amend or rewrite historical reviews or TSC resolutions.
Changes to authority, architecture, or release status require the applicable governing record.

## 4. Programme Principles

1. **Authority before adoption.** No work package may convert a draft rule into an authoritative rule.
2. **Dependency order before document order.** Work proceeds according to prerequisites, not the order in which documents were originally written.
3. **Evidence before completion.** A work package is not complete because its deliverables exist.
4. **Smallest adequate change.** Existing authoritative documents are strengthened before new specifications are created.
5. **No duplicate authority.** Indexes, plans, reviews, and evidence records must point to their governing sources.
6. **Historical integrity.** Prior decisions and reviews remain readable and are not silently rewritten.
7. **Fail closed.** Missing authority, unowned work, unresolved critical findings, or ambiguous release scope blocks progression.
8. **Bounded v1.0.** The programme establishes a coherent standard, not every future AIOS capability.
9. **Explicit deferral.** Deferred work remains visible with its reason, dependency, and future trigger.
10. **Independent interpretation.** The programme must demonstrate that an independent team can apply the standard without founder knowledge.

## 5. Delivery Strategy

Delivery is organized into three dependency-connected streams.

### Stream A — Authority and architectural boundary

WP-001 through WP-003 establish constitutional authority, decision rights, and the bounded Reference
Architecture.

### Stream B — Control, requirements, and evidence

WP-004 through WP-008 establish the requirements baseline, Asset Register, traceability, conformance,
and minimum evidence model.

### Stream C — Exercising and ratification

WP-009 through WP-011 exercise governance and release controls, then submit the integrated baseline for
v1.0 ratification.

Streams may progress in parallel only where the dependency graph permits it. Parallel activity does
not authorize a downstream work package to close before its prerequisites are complete.

## 6. Programme Governance

### 6.1 Authority roles

The following roles are required by the existing documents. This programme does not appoint them.

| Role | Programme responsibility | Current evidence |
|---|---|---|
| Constitutional Authority | Ratifies constitutional authority, amendments, and constitutional interpretation. | Required by AIOS-0001; not yet operationally appointed. |
| Technical Steering Committee | Makes formal programme and release decisions within its mandate. | AIOS-TSC-0001 exists; permanent mandate and succession remain incomplete. |
| Architecture Authority | Owns architectural coherence and the Reference Architecture. | Defined conceptually; holder not recorded. |
| Programme Owner | Coordinates work packages, status, dependencies, risks, and reporting. | Required for this plan; unassigned. |
| Work Package Owner | Delivers a named work package and its evidence. | Must be assigned before work begins. |
| Register Custodian | Controls identity, metadata, indexes, and relationship integrity. | Defined by AIOS-0002; not appointed. |
| Review Authority | Assigns independent reviewers and closes review records. | Defined conceptually; not operationally constituted. |
| Release Authority | Decides whether a named baseline can become effective. | Defined by the Framework; no holder is recorded. |
| Risk, Security, and Privacy Authorities | Accept or reject residual risks and specialist controls. | Roles are defined conceptually; appointments remain open. |

### 6.2 Programme decision rule

This plan may coordinate work and report status. It may not:

- ratify the Constitution;
- approve the Reference Architecture;
- accept residual constitutional, security, privacy, or governance risk;
- declare conformance;
- change the v0.1.0 release decision; or
- release AIOS v1.0.

Those decisions remain with the applicable authority after WP-001 and WP-002 establish the authority
model.

## 7. Work Package Structure

Every work package must maintain:

- identifier and name;
- purpose and bounded scope;
- existing authoritative owner;
- accountable delivery owner;
- dependencies and blocked-by conditions;
- deliverables;
- completion evidence;
- exit criteria;
- risks and residual risk;
- current status; and
- affected assets and release impact.

Work packages may amend existing documents or create controlled evidence assets. They do not
automatically create new specifications.

## 8. Dependency Management

### 8.1 Dependency rules

- A work package may begin when its prerequisites are sufficiently defined for safe work.
- A work package may not close until every mandatory dependency is complete or explicitly accepted by the applicable authority.
- A dependency on an unappointed authority is a governance blocker, not an informal invitation to assume authority.
- A downstream deliverable may be drafted provisionally, but its status must remain non-authoritative until the prerequisite is complete.
- Dependency changes require an update to this plan and the affected Asset Register relationships.

### 8.2 Programme dependency graph

The graph uses `A → B` to mean that B depends on A for authority, interpretation, evidence, or release
validity.

```mermaid
graph TD
    WP001["WP-001 Constitutional Authority"] --> WP002["WP-002 Authority and Decision Matrix"]
    WP002 --> WP003["WP-003 Foundations Reference Architecture"]
    WP002 --> WP005["WP-005 Asset Register Population"]
    WP002 --> WP008["WP-008 Engineering Evidence Model"]

    WP003 --> WP004["WP-004 Foundations Requirements Baseline"]
    WP003 --> WP006["WP-006 Traceability Baseline"]
    WP004 --> WP006
    WP005 --> WP006

    WP004 --> WP008
    WP006 --> WP007["WP-007 Conformance Baseline"]
    WP008 --> WP007

    WP001 --> WP009["WP-009 Governance Exercise"]
    WP002 --> WP009
    WP003 --> WP009
    WP004 --> WP009
    WP005 --> WP009
    WP006 --> WP009

    WP004 --> WP010["WP-010 Release Rehearsal"]
    WP005 --> WP010
    WP006 --> WP010
    WP007 --> WP010
    WP008 --> WP010
    WP009 --> WP010

    WP010 --> WP011["WP-011 AIOS v1.0 Ratification"]
```

### 8.3 Programme critical path

The structural critical path is:

**WP-001 → WP-002 → WP-003 → WP-004 → WP-006 → WP-008 → WP-007 → WP-010 → WP-011**

WP-005 must converge before WP-006. WP-009 may prepare governance exercises after WP-002 reaches
Review Ready. Execution of a WP-003-related exercise requires Review Ready WP-003 material, but does
not require WP-003 to be Complete or Effective. WP-009 must complete the exercises required by WP-010
before the release rehearsal can close.

WP-009 produces operational governance evidence consumed by WP-001 for final constitutional
readiness and by WP-011 for ratification. This is an evidence dependency, not a reverse execution
dependency. WP-009 exercises the authority and review routes; it does not accept WP-003, and its
exercise evidence is not a prerequisite for the existence or authoring of the architecture.

### 8.4 Parallel work

After WP-002 is complete:

- WP-003 may draft the architectural boundary and prepare Review Ready evidence.
- WP-005 may begin provisional registration of known baseline assets where the Register process
  permits it.
- WP-008 may prepare evidence-model work from the existing Framework and Register.

The preceding activities remain non-effective until the applicable authority, review, registration,
and release conditions are satisfied.

After WP-003 and WP-004 are sufficiently defined:

- WP-006 may construct the traceability baseline.
- WP-009 may prepare governance exercises.

Parallel work must not create conflicting terminology, identifiers, or authority assumptions.

### 8.5 Blocked work

| Work package | Blocked by |
|---|---|
| WP-002 | None — WP-001 constitutional baseline approved; WP-002 coverage closure remains |
| WP-003 | WP-001 and WP-002 for authorized drafting; constitutional transition, effective M-11 authority, terminology readiness, review, and registration for normative acceptance |
| WP-004 | WP-003 Review Ready material for the final requirements baseline; provisional drafting may use existing authoritative sources |
| WP-005 | WP-001, WP-002, and Register authority; final architecture registration consumes the allocated architecture identity and relationships |
| WP-006 | WP-003, WP-004, and WP-005 |
| WP-007 | WP-004, WP-006, and WP-008 |
| WP-009 | WP-002 is Review Ready and each exercised asset has reached its exercise-entry criteria; WP-003 supplies Review Ready material but WP-009 does not accept it |
| WP-010 | WP-004 through WP-009 |
| WP-011 | WP-010 and integrated review evidence |

## 9. Milestone Definition

| Milestone | Name | Required work packages | Exit condition | Status |
|---|---|---|---|---|
| M-000 | Programme Authorization | Programme plan | Programme owner and TSC review path recorded. | Not Started |
| M-001 | Authority Established | WP-001, WP-002 | Constitutional authority and decision rights are adopted. | In Progress |
| M-002 | Architectural Boundary | WP-003 | Reference Architecture has completed the required reviews, has normative M-11 acceptance from the effective Architecture Authority, and is registered for v1.0 scope; this milestone does not itself make the asset Released. | Not Started |
| M-003 | Foundations Control Baseline | WP-004, WP-005, WP-006, WP-008 | Requirements, assets, traceability, and evidence model are synchronized. | Not Started |
| M-004 | Governance Exercised | WP-007, WP-009 | Conformance and governance processes produce reviewable evidence. | Not Started |
| M-005 | Release Candidate | WP-010 | An independent party can reproduce the release package and readiness decision. | Not Started |
| M-006 | AIOS v1.0 Ratification | WP-011 | The authorized TSC changes the standard and release status through an official decision. | Not Started |

## 10. Exit Criteria

### 10.1 Work package exit

A work package may move to `Complete` only when:

1. Its deliverables exist at canonical locations.
2. Its authoritative owner and accountable delivery owner are recorded.
3. Required reviews are complete.
4. Findings have dispositions and owners.
5. Completion evidence is linked and independently inspectable.
6. Dependencies and affected assets are updated.
7. The applicable authority records acceptance.
8. No unresolved blocker is hidden as a documentation task.

### 10.2 Programme exit

The programme may move to completion only when:

- constitutional authority is ratified;
- the Authority and Decision Matrix is operational;
- the Reference Architecture is accepted for the v1.0 boundary;
- the Foundations requirements baseline is approved;
- all release-included assets are registered and synchronized;
- bidirectional traceability has passed independent audit;
- at least one bounded conformance profile has evidence;
- governance and review exercises have been completed;
- the release rehearsal has been independently reproduced;
- all critical findings are closed or formally accepted by the appropriate authority; and
- the TSC has issued the formal v1.0 decision.

## 11. Acceptance Criteria

The programme is acceptable only if:

1. No work package creates authority outside the existing hierarchy.
2. Every work package maps to an approved finding, existing document responsibility, or an explicitly authorized Reference Architecture requirement.
3. Work package status is supported by evidence.
4. Requirements, architecture, evidence, risks, decisions, and release assets are linked.
5. The same lifecycle and authority interpretation is produced by an independent team.
6. Deferrals identify a reason, owner, trigger, and future dependency.
7. Historical documents remain unchanged except through controlled successor records.
8. The release package is bounded, reproducible, and fail-closed.

## 12. Evidence Requirements

Every work package must produce evidence appropriate to its risk and authority.

Minimum evidence includes:

- source and target asset identifiers;
- version and status;
- scope and exclusions;
- owner and reviewer;
- decision or approval authority;
- assumptions and dependencies;
- findings and dispositions;
- verification and validation method;
- residual risk and exceptions;
- change history; and
- release impact.

Evidence must distinguish:

- proposed work from accepted work;
- review from approval;
- registration from release;
- verification from validation;
- conformance claim from conformance evidence; and
- programme progress from release authorization.

## 13. Risk Management

Programme risk is managed under the risk principles in the Architecture Framework and the risk
requirements in the Asset Register.

| Risk | Impact | Treatment | Owner status |
|---|---|---|---|
| Constitutional authority remains unresolved | No downstream decision can become legitimate. | Make WP-001 the first gate; do not treat interim administration as ratification. | Unassigned |
| Authority Matrix becomes architecture-specific too early | Governance becomes coupled to an unfinished architecture. | Use class, risk, scope, and lifecycle authority first; refine after WP-003. | Unassigned |
| Reference Architecture expands beyond v1.0 | Programme becomes an unbounded architecture project. | Enforce explicit scope and exclusions at WP-003. | Unassigned |
| Requirements baseline becomes a decomposition of the entire Constitution | Excessive scope and maintenance burden. | Limit WP-004 to v1.0 Foundations obligations. | Unassigned |
| Asset Register is treated as complete because an inventory exists | False traceability and release confidence. | Require mandatory metadata, relationships, ownership, and audit evidence. | Unassigned |
| Conformance claims precede evidence | AIOS credibility and interoperability meaning are weakened. | Block claims until WP-007 evidence exists. | Unassigned |
| Governance exercise is simulated without real dispositions | Process appears complete without proving authority. | Require findings, decisions, dissent, appeal, and closure records. | Unassigned |
| Release rehearsal is mistaken for release | v1.0 may be declared without ratification. | WP-010 explicitly produces a candidate only; WP-011 remains authoritative. | Unassigned |
| Programme document becomes a competing authority | Control duplication and governance drift. | Keep this plan subordinate and link every decision to its source authority. | Unassigned |

## 14. Change Control

Programme changes follow the change principles in Architecture Framework §19.

A programme change is required when a proposed change affects:

- work package scope;
- dependency order;
- milestone exit criteria;
- v1.0 boundary;
- release-critical evidence;
- authority responsibility;
- deferred work status; or
- programme completion criteria.

The change record must state the problem, alternatives, affected work packages, risks, dependencies,
compatibility impact, evidence impact, reviewers, and required decision authority.

Historical reviews and TSC resolutions must not be rewritten to make the programme appear complete.

### 14.1 Recorded change annotation — WP-003 programme-definition provenance correction (evidentiary only)

This annotation documents an evidence-integrity correction only. It changes no programme scope, dependency order, milestone exit criteria, v1.0 boundary, release-critical evidence, authority responsibility, deferred-work status, or completion criterion.

- **Provenance defect:** The corrected WP-003 programme definition in Section 21 existed as an uncommitted working-tree modification while WP-003 drafting proceeded. The governed source revision baseline is commit 43b137ef261af87edc7d7e34e28acabbb6177e94 (43b137e), which does not contain that correction; without this annotation, readers could mistake the working tree for the committed programme state.
- **Correction:** The provenance distinction between the committed source baseline, the working-tree correction present during drafting, and the future committed correction is now recorded here and in the WP-003 architecture and discovery artifacts. The substantive WP-003 definition already present in the working tree is preserved unchanged.
- **Affected work package:** WP-003 Foundations Reference Architecture — definition provenance only. Its current status remains **Not Started**, and no new programme state is created.
- **Risk:** Evidence-integrity risk only: provenance ambiguity between the committed baseline and the working-tree correction could corrupt traceability of WP-003 inputs. No technical or governance risk is introduced or treated by this annotation.
- **Why this does not authorize acceptance or release:** This annotation is evidentiary and provenance-only. It does not authorize WP-003 acceptance, effectiveness, conformance, ratification, identifier allocation, bootstrap, or any release state change; AIOS v0.1.0 Foundations remains NOT READY. No new authority is created or exercised; the annotation is recorded under this plan's existing change-control principles and remains subordinate to the applicable authorities.

## 15. Progress Tracking

The programme uses the following statuses exactly:

| Status | Meaning |
|---|---|
| Not Started | No authorized delivery activity has begun. |
| Planned | Scope, dependencies, and intended evidence are defined; delivery has not begun. |
| In Progress | Authorized delivery activity is underway. |
| Under Review | Deliverables exist and are being evaluated by the required reviewers. |
| Complete | Exit criteria and acceptance evidence are satisfied. |
| Deferred | Work is intentionally postponed with a recorded reason, trigger, and future owner. |

Status updates must include:

- current status;
- last evidence produced;
- next required action;
- blocked-by condition;
- owner;
- open findings; and
- release impact.

No work package in this initial plan is marked complete. The programme has not started.

## 16. Review Cadence

The following cadence is proposed for adoption by the Programme Owner and TSC; it is not an
independent grant of governance authority:

- programme control review at least once per active delivery cycle;
- work package status update before each programme control review;
- milestone review at every exit gate;
- immediate review for a Critical finding, authority conflict, or dependency failure;
- integrated release review after WP-010; and
- constitutional and TSC ratification review at WP-011.

The final cadence, participants, and records are themselves subject to WP-001 and WP-002 authority.

## 17. Release Alignment

AIOS v0.1.0 Foundations is the intermediate control baseline, not the final programme outcome.

The current v0.1.0 release remains **NOT READY** under AIOS-REV-0002 and AIOS-TSC-0001.

This programme does not change that release status. Work performed under this plan may produce
evidence required for a future v0.1 re-review and ultimately AIOS v1.0.

AIOS v1.0 may only be considered when:

- the required authority is adopted;
- the v1.0 boundary is explicit;
- required assets are registered;
- evidence and conformance claims are bounded;
- release rehearsal succeeds; and
- the TSC issues a new formal decision.

## 18. Deferred Work

The following work is not required for the coherent v1.0 standard and remains deferred in accordance
with AIOS-TSC-0001:

- federated registers and cross-organization conformance;
- physical-action conformance;
- signed evidence and cryptographic provenance;
- graph visualization and advanced impact analysis;
- long-term support and sustainability controls; and
- advanced behavioural compatibility benchmarks.

Deferral does not authorize these capabilities. Each requires a future scope decision, dependency
analysis, owner, and evidence plan.

## 19. Future Programme Evolution

Future programme plans may be created when a change cannot be managed as a revision to this plan.

A successor programme must identify:

- the superseded programme version;
- the new objective;
- changed assumptions and dependencies;
- affected authorities and releases;
- retained and retired work packages;
- migration and evidence requirements; and
- the authority approving the successor programme.

The programme model should scale through controlled work-package views, not by creating a separate
specification for every delivery activity.

## 20. References

### 20.1 Normative repository references

- [AIOS-0000 Operating Charter](../governance/AIOS-0000-operating-charter.md)
- [AIOS-0001 Constitution](../governance/AIOS-0001-constitution.md)
- [AIOS-0000A Architecture Framework](../architecture/AIOS-0000A-architecture-framework.md)
- [AIOS-0002 Engineering Asset Register](../register/AIOS-0002-engineering-asset-register.md)
- [AIOS-GOV-CORE-000002 Governance Authority Inventory](../governance/AIOS-GOV-CORE-000002-governance-authority-inventory.md)
- [AIOS-REL-0001 Repository Information Architecture](../architecture/AIOS-REL-0001-repository-information-architecture-release-packaging.md)

### 20.2 Review and decision references

- [AIOS-REV-0002 Release Readiness Assessment](../reviews/AIOS-REV-0002-release-readiness-assessment.md)
- [AIOS-ARCH-0001 Baseline Consolidation Review](../reviews/AIOS-ARCH-0001-baseline-consolidation-review.md)
- [AIOS-TSC-0001 Resolution](../governance/AIOS-TSC-0001-resolution-rev-0002.md)
- [AIOS-GOV-CORE-000003 Constitutional Baseline Freeze Record](../governance/AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md)

### 20.3 Programme input references

- Repository hardening audit — prior approved assessment input; no separate authoritative repository path is assumed.
- Internal Engineering-System Assessment — prior approved assessment input; no separate authoritative repository path is assumed.
- Architectural Dependency Analysis — prior approved dependency assessment input; no separate authoritative repository path is assumed.

## 21. Work Package Register

WP-001 is currently **Approved**; WP-002 is **Approved for baseline control**; all later work packages
remain **Not Started**. Their owners are identified by existing authority, not invented as named
people or teams.

### WP-001 — Constitutional Authority

**Purpose:** Establish the constitutional authority required to ratify AIOS governance, amendments,
interpretations, and the Authority Matrix.

**Ownership boundary:** WP-001 defines constitutional authority, governance rules, and required evidence. It does not execute governance exercises. Operational amendment, emergency, appeal, dissent, closure, and re-review exercises are owned by WP-009.

**Evidence dependency:** WP-001 consumes the operational evidence produced by WP-009 when determining constitutional readiness for ratification. This is a downstream evidence dependency and does not make WP-009 responsible for constitutional design or reverse the execution dependency graph.

**Existing authoritative owner:** AIOS-0001 §§018, 030, and 039; TSC under the authority model to be
established. Current constitutional authority is not operationally appointed.

**Dependencies:** Existing Constitution; Architecture Framework §16; AIOS-TSC-0001; applicable external
legal or institutional authority.

**Deliverables:** Ratification authority record; appointment and succession rules; quorum or decision
threshold; conflict-of-interest controls; appeal route; emergency authority and expiry; amendment
authority; public decision-record requirements.

**Completion evidence:** Independent Constitutional Review of the bootstrap clarification; the
[AIOS-GOV-CORE-000003 Constitutional Baseline Freeze Record](../governance/AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md);
and the approved Section 018/039 boundary. WP-009 evidence remains required for any later
constitutional-readiness or ratification decision; it does not reopen this approved baseline.

**Exit criteria:** The constitutional source defines a bounded, deterministic authority model and the
conditions under which an authorized body may operate it without relying on undocumented founder
authority. This baseline approval does not assert that bootstrap execution or constitutional
transition has occurred.

**Risks:** Circular legitimacy, governance capture, permanent emergency authority, or treating interim
administration as ratification.

**Current status:** Approved

**Implementation evidence:** AIOS-0001 Sections 018 and 039 define the approved bootstrap
establishment boundary; the Independent Constitutional Review found no remaining constitutional
defect; and the [Constitutional Baseline Freeze Record](../governance/AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md)
records the approval and freeze. AIOS-BOOT-0001 remains non-effective; bootstrap execution,
constitutional transition, and release ratification remain separate future evidence activities.

### WP-002 — Authority & Decision Matrix

**Purpose:** Translate constitutional authority into bounded operational decision rights.

**Ownership boundary:** WP-002 defines the operational authority matrix, decision boundaries, and delegation rules. It does not execute governance exercises. Boundary-case, conflict, appeal, and decision exercises are executed by WP-009 and linked as evidence.

**Existing authoritative owner:** AIOS-0001 §018 and §030; Architecture Framework §16; TSC resolution.

**Governing specification:** [AIOS-GOV-CORE-000002 — Governance Authority Inventory](../governance/AIOS-GOV-CORE-000002-governance-authority-inventory.md).

**Dependencies:** Approved WP-001 constitutional baseline; the [Governance Authority Inventory](../governance/AIOS-GOV-CORE-000002-governance-authority-inventory.md);
approved terminology and lifecycle concepts from the existing Framework and Asset Register.

**Deliverables:** Derived authority matrix covering every governance action in the
[Governance Authority Inventory](../governance/AIOS-GOV-CORE-000002-governance-authority-inventory.md);
constitutional, architecture, requirements, ADR,
risk, security, privacy, Asset Register, conformance, release, deprecation, withdrawal, and emergency
decisions; delegation and escalation rules; decision effective-date rules.

**Completion evidence:** Independently reviewed and approved matrix; deterministic classification test cases; and, after WP-002 reaches Review Ready, linked conflict, appeal, and decision-exercise evidence produced by WP-009. WP-009 evidence is downstream completion evidence and is not a prerequisite to begin WP-002 or submit it for Independent Review.
The record must map each matrix row to one or more inventory identifiers, and must show that every
inventory action is fully routed or has an approved deferred disposition. Each decision class must
map to exactly one Primary Decision Authority, Required Reviewers, Required Consultees, Evidence
Providers, Records Custodian, and Appeal Authority.

The coverage evidence shall report fully routed, partially routed, unrouted, and ambiguous
inventory actions separately. It shall not treat a candidate or partial route as deterministic.

**Exit criteria:** Every inventory action has a deterministic matrix route or an approved deferred
disposition. Every substantive decision class has exactly one Primary Decision Authority and
the required reviewer, consultee, evidence, records, appeal, and escalation route. WP-002 reaches
Review Ready before WP-009 exercise evidence; it reaches Complete only after Independent Review,
applicable approval, and the required WP-009 evidence.

**Risks:** Coupling authority to an unfinished architecture; assigning authority by document authorship;
creating a second governance hierarchy.

**Current status:** Approved for baseline control

**Implementation evidence:** Approved v0.8.0 [AIOS-GOV-CORE-000001 - Authority & Decision Matrix](../governance/AIOS-GOV-CORE-000001-authority-and-decision-matrix.md) is the derived implementation of [AIOS-GOV-CORE-000002 - Governance Authority Inventory](../governance/AIOS-GOV-CORE-000002-governance-authority-inventory.md) and is synchronized to the approved WP-001 constitutional boundary. The inventory-to-matrix coverage is currently: 46 actions fully routed, 0 partially routed, 14 deferred, 0 unrouted, and 0 ambiguous. The eight reusable pattern models close the genuine routing gaps. The emergency boundary clarification now states that GP-02 governs containment and automatic expiry, G-19 is the exclusive deferred constitutional renewal route, and durable release-state changes remain M-16 decisions. The fourteen deferred actions remain explicit non-effective controls pending constitutional, operational, or external evidence. WP-002 is approved for baseline control; the Matrix and Inventory remain non-effective pending registration, constitutional bootstrap, applicable authority appointment, and required downstream evidence. WP-009 governance-exercise evidence remains outstanding.

**Recommended next activity:** WP-003 Foundations Reference Architecture, after the first immutable
Git baseline and a permitted provisional registration or identifier-intake path are available.
Complete registration remains an acceptance and baseline dependency, not an authoring prerequisite.
WP-003 remains Not Started and is not initiated by this status update.

### WP-003 — Foundations Reference Architecture

**Purpose:** Define one bounded AIOS v1.0 Foundations Reference Architecture. The specification
establishes the conceptual system boundary to which requirements, risks, security and privacy
controls, interfaces, evidence, conformance, and future implementation profiles apply.

**Ownership boundary:** WP-003 owns architecture definition, architecture authoring evidence,
architecture completeness, architecture-specific findings, and revisions. It does not own
constitutional authority, governance policy, requirements, conformance, evidence-model semantics,
asset registration, release procedure, runtime implementation, or product design.

Architecture Review Authority owns technical architecture review. Independent Review Authority owns
independent challenge and review evidence. The effective Architecture Authority owns normative
architecture acceptance through M-11. WP-009 owns governance-exercise execution and exercise
evidence; it does not accept, approve, or become the acceptance authority for WP-003.

**Existing authoritative owner:** TSC-authorized new architecture specification; Architecture Framework
§1, §3, §16, and §21. WP-003 must consume constitutional and Matrix authority and must not create an
Architecture Authority, expand M-11, or reinterpret the Constitution.

**Dependencies:** WP-001 and WP-002 provide the approved constitutional and decision-control
baseline. Existing Architecture Framework and Asset Register terminology remains authoritative.
Constitutional bootstrap, effective Architecture Authority delegation, completed independent review,
and allocated registration metadata are prerequisites for normative acceptance or effectiveness, not
prerequisites for non-effective drafting and review preparation. If a required authority is
unavailable, the programme fails closed.

**Lifecycle interpretation:** WP-003 uses the Architecture Framework lifecycle:

Draft → Review → Revision → Accepted → Released → Deprecated → Archived

Review Ready is a submission/readiness predicate for entry to Review. It is not a new lifecycle
state and does not create authority. Accepted means normative acceptance after a valid authority
decision. Released is the effective baseline/release state. Effective is not an additional
lifecycle authority or state.

**Pre-bootstrap boundary:** Before constitutional transition, WP-003 may perform architecture
drafting, self-review, Review Ready preparation, independent architecture review, findings, revision,
provisional evidence production, and provisional registration metadata where the Register process
permits it. Independent architecture review is distinct from Independent Bootstrap Validation and
does not create constitutional authority.
Pre-bootstrap work MUST NOT create normative acceptance, effective Architecture Authority,
constitutional governance, release authority, or effective release state. Independent review findings
cannot substitute for acceptance. No alternate authority may be inferred when M-11 authority is
unavailable.

**Authoritative scope and deliverables:** The single Foundations Reference Architecture shall define,
at a conceptual and provider-neutral level:

- Foundations system scope and explicit exclusions;
- conceptual modules, components, layers, responsibilities, and boundaries;
- authority, trust, data, evidence, security, and privacy boundaries;
- interfaces and dependency classes;
- conceptual data, evidence, and control flows;
- human oversight and human action boundaries;
- deployment assumptions and provider-neutrality assumptions;
- relationships to future runtime, provider, physical-action, and enterprise profiles;
- architecture invariants, constraints, assumptions, risks, and owned open questions; and
- relationships to the Constitution, Architecture Framework, Requirements Baseline, Asset Register,
  traceability, conformance, evidence, governance exercises, release, and ratification.

These outputs are views or annexes of one architecture specification. They are not separate
architecture authorities.

**Explicit exclusions:** WP-003 MUST NOT define or own:

- the requirements baseline;
- conformance profiles or conformance claims;
- the engineering evidence model;
- governance policy or authority routing;
- release procedures or release approval;
- Asset Register ownership or index control;
- the complete traceability baseline;
- runtime, API, storage, or deployment implementation;
- deployment topology, provider selection, or model selection;
- product or user-interface design; or
- physical-action implementation.

WP-003 may define the conceptual boundaries and constraints required by those downstream packages.
It must not define APIs, database schemas, cloud or provider selections, model selections, runtime
implementations, physical machinery, or product features.

**Terminology control:** Architecture Framework and Asset Register definitions shall be reused.
Architecture-specific terms such as conceptual component, boundary view, and profile relationship may
be defined locally only where necessary to explain this architecture. A local meaning must not
override an authoritative definition. Any unresolved global terminology conflict remains an open
prerequisite or review finding and must not be silently resolved inside WP-003.

**Downstream interfaces:**

| Consumer | Information consumed | Dependency meaning |
|---|---|---|
| WP-004 Requirements Baseline | Scope, components, responsibilities, interfaces, and constraints | Provisional requirements may be drafted earlier; the final baseline consumes Review Ready or accepted scope |
| WP-005 Asset Register Population | Architecture identity, version, owner, dependencies, and relationships | Provisional metadata may be registered earlier; final registration consumes the allocated identity and relationships |
| WP-006 Traceability Baseline | Architecture anchors and upstream/downstream relationships | Final traceability coverage consumes the architecture and requirements baselines |
| WP-007 Conformance Baseline | Architectural boundaries, constraints, exclusions, and applicable claims boundary | Conformance work may prepare provisionally; final profile evidence consumes accepted boundaries |
| WP-008 Engineering Evidence Model | Evidence boundaries, provenance boundaries, evidence responsibilities, and limitations | Evidence-model work may prepare from existing sources; final semantics consume stable architecture boundaries |
| WP-009 Governance Exercise | Architecture authority boundaries and representative decision/review scenarios | Exercise material may consume Review Ready architecture; WP-009 does not accept WP-003 |
| WP-010 Release Rehearsal | Release applicability, architecture baseline dependencies, exclusions, and release-impact boundaries | Release rehearsal consumes Released architecture and required supporting evidence |
| WP-011 AIOS v1.0 Ratification | Approved architecture baseline and supporting review, traceability, conformance, and release evidence | Ratification consumes the integrated release package; WP-003 does not ratify itself |

**Evidence and acceptance criteria:** Document existence is not completion. WP-003 completion evidence
must distinguish:

1. architecture identity and registration status;
2. scope, exclusions, structure, components, responsibilities, interfaces, and dependencies;
3. data, evidence, authority, trust, security, privacy, human oversight, and human action boundaries;
4. provider neutrality, deployment assumptions, constraints, assumptions, risks, invariants, and open questions;
5. upstream and downstream traceability;
6. downstream usability walkthroughs;
7. architecture self-review and recorded alternatives;
8. Architecture Review Authority evidence;
9. Independent Review Authority evidence;
10. finding dispositions with owners, evidence, and re-review conditions;
11. normative M-11 acceptance by the effective Architecture Authority; and
12. separate release/effectiveness evidence through the applicable release route.

Formal M-11 acceptance requires constitutional transition, an effective Architecture Authority
delegation, the required evidence, and completion of the applicable reviews. A review record or
WP-009 exercise record is not acceptance.

**Failure and change handling:** Missing authority, evidence, registration, or required review fails
closed. Review findings return the asset to Revision or block it. Later requirements or evidence that
reveal an architectural defect require a controlled change, ADR, revision, or successor record; the
accepted historical record must not be silently rewritten. Superseded architecture remains readable,
linked, and traceable to its successor.

**Asset identifier control:** The proposed identifier AIOS-ARC-CORE-000001 is not allocated by
WP-003 and is not created by this programme correction. Allocation or provisional reservation remains
subject to the existing Asset Register process and the Records and Asset Register Custodian. If that
process cannot reserve an identifier at intake, identifier allocation remains a prerequisite.

**Risks:** Scope expansion, implementation leakage, vendor-specific assumptions, unsupported
effectiveness claims, terminology drift, authority substitution, and a semantic dependency cycle
between WP-003 and WP-009.

**Current status:** Not Started

### WP-004 — Foundations Requirements Baseline

**Purpose:** Define the smallest complete set of requirements needed to establish AIOS v1.0 as a governed
engineering standard.

**Existing authoritative owner:** Architecture Framework §8; Asset Register §25; requirements authority
after WP-002.

**Dependencies:** WP-001; WP-002; WP-003; normalized terminology.

**Deliverables:** Atomic v1.0 requirements covering authority, scope, identity, lifecycle, traceability,
review, evidence, conformance, risk, security, privacy, change, and release; owner; priority; risk;
acceptance criteria; verification; validation; deferred constitutional aspirations.

**Completion evidence:** Requirements review; bidirectional coverage audit; orphan and ambiguity report;
TSC or authorized acceptance record.

**Exit criteria:** Every v1.0 requirement is atomic, owned, bounded, testable or validatable, and mapped
to a release decision.

**Risks:** Treating the entire Constitution as the requirements baseline; requirements explosion; hidden
assumptions; unverifiable obligations.

**Current status:** Not Started

### WP-005 — Engineering Asset Register Population

**Purpose:** Convert the provisional inventory into authoritative records for all v1.0 assets.

**Existing authoritative owner:** AIOS-0002 §§1, 10–20, 34–39; Register Custodian after WP-002.

**Dependencies:** WP-001; WP-002; AIOS-0002 identifier and metadata rules.

**Deliverables:** Registered assets; typed or approved legacy identifiers; ownership; review and release
states; versions; locations; dependencies; relationships; Master Index; category views; archive and
alias decisions.

**Completion evidence:** Register audit; duplicate-ID report; mandatory-metadata report; ownership report;
index synchronization check; release membership reconciliation.

**Exit criteria:** Every v1.0 asset is registered, owned, classified, linked, and assigned a valid state.

**Risks:** Treating the provisional inventory as complete; invented ownership; identity migration without
historical aliases; index divergence.

**Current status:** Not Started

### WP-006 — Traceability Baseline

**Purpose:** Establish the bidirectional evidence graph connecting intent, requirements, architecture,
decisions, assets, evidence, risks, and release.

**Existing authoritative owner:** Architecture Framework §8 and FDR-004; Asset Register §§17, 25, 34,
and 36.

**Dependencies:** WP-003; WP-004; WP-005; WP-002 authority rules.

**Deliverables:** Requirements-to-architecture matrix; decision relationships; asset dependency graph;
evidence and risk links; release coverage; orphan, dangling-link, conflict, and cycle reports.

**Completion evidence:** Independent traceability audit; coverage report; unresolved-link dispositions;
registered relationship records.

**Exit criteria:** Every release-critical requirement has upstream rationale and downstream architecture,
owner, review, verification, risk, and release relationships.

**Risks:** False completeness from link presence; circular dependencies; missing external evidence;
relationship semantics being used inconsistently.

**Current status:** Not Started

### WP-007 — Conformance Baseline

**Purpose:** Establish bounded, evidence-backed conformance meaning for the initial AIOS profiles.

**Existing authoritative owner:** Architecture Framework §10; Constitution conformance obligations;
Asset Register Implementation and Release Index sections; Architecture Authority and TSC.

**Dependencies:** WP-002; WP-003; WP-004; WP-006; WP-008.

**Deliverables:** Profile requirement sets; claim boundary; applicable versions; assessment method; valid
and invalid examples; exception rules; suspension and revocation rules; revalidation conditions.

**Completion evidence:** At least one accepted bounded profile; positive and negative conformance examples;
independent interpretation test; recorded limitations and evidence.

**Exit criteria:** A claimant can state exactly what is and is not covered by an AIOS conformance claim.

**Risks:** Compliance labels without evidence; profile proliferation; conformance claims exceeding the
Reference Architecture; unreviewed exceptions.

**Current status:** Not Started

### WP-008 — Engineering Evidence Model

**Purpose:** Define the minimum semantics needed for AIOS to distinguish assertion, verification,
validation, provenance, uncertainty, limitation, exception, and acceptance evidence.

**Existing authoritative owner:** Constitution §§007–008; Architecture Framework §§10, 13, and 18;
Asset Register §§10, 20, 30, and 34.

**Dependencies:** WP-001; WP-002; bounded scope from WP-003; initial requirements from WP-004.

**Deliverables:** Amendments to existing evidence requirements; evidence classifications; provenance and
source rules; limitation and uncertainty fields; access and retention rules; minimum security and privacy
evidence; sample controlled evidence records.

**Completion evidence:** Evidence review; sample evidence chain; provenance-loss or limitation test;
security and privacy review; accepted evidence records.

**Exit criteria:** Every v1.0 conformance, release, risk, and acceptance claim identifies the evidence,
limitations, source, version, and authority on which it depends.

**Risks:** Over-engineering cryptographic provenance; evidence leakage; confusing verification with
validation; treating narrative rationale as sufficient proof.

**Current status:** Not Started

### WP-009 — Governance Exercise

**Purpose:** Demonstrate that the adopted governance and review lifecycle operates on real bounded work.

**Ownership boundary:** WP-009 is the execution owner for governance and review exercises. It produces operational evidence for amendment, emergency, appeal, dissent, decision, closure, and re-review scenarios. It does not define constitutional authority, amend governance rules, or replace the authority model owned by WP-001 and WP-002.

**Existing authoritative owner:** Constitution §039; Architecture Framework §§11, 15, 16, and 21;
TSC and Review Authority.

**Dependencies:** WP-001; WP-002; WP-003; WP-004; WP-005; WP-006.

**Deliverables:** Executed architecture review; governance decision; ADR or equivalent decision record;
risk and exception record; dissent or appeal exercise; finding closure and re-review records.

**Completion evidence:** Complete exercise record with reviewers, conflicts, evidence, findings,
dispositions, owners, decisions, and re-review outcome.

**Exit criteria:** The process demonstrates independent challenge, authorized decision, visible dissent,
bounded exception, and traceable closure.

**Risks:** Simulated approval without real authority; ceremonial review; unresolved findings hidden by
milestone pressure.

**Current status:** Not Started

### WP-010 — Release Rehearsal

**Purpose:** Prove that the v1.0 release can be assembled, assessed, reproduced, supported, corrected,
or withdrawn using the approved controls.

**Existing authoritative owner:** Architecture Framework §§15 and 19; Asset Register §§21 and 36;
release records; Release Authority after WP-002.

**Dependencies:** WP-004; WP-005; WP-006; WP-007; WP-008; WP-009.

**Deliverables:** Candidate manifest; exact asset and version list; dependency report; readiness gates;
integrity record; compatibility and limitations; support boundary; rollback or withdrawal procedure;
post-release review plan.

**Completion evidence:** Independent manifest reproduction; gate evidence; integrity verification;
release-risk review; documented rehearsal findings.

**Exit criteria:** An independent release owner can reproduce the candidate and identify why it is or is
not ready without relying on undocumented knowledge.

**Risks:** Rehearsal mistaken for release; incomplete asset membership; missing authority; unsupported
compatibility claims; no recovery path.

**Current status:** Not Started

### WP-011 — AIOS v1.0 Ratification

**Purpose:** Integrate the evidence, close or accept residual findings, and obtain the formal decision that
AIOS v1.0 is a governed engineering standard.

**Existing authoritative owner:** Constitution §039; Architecture Framework §24 and §26; AIOS-TSC-0001;
Technical Steering Committee and Constitutional Authority.

**Dependencies:** WP-001 through WP-010; integrated independent review; complete release rehearsal.

**Deliverables:** Integrated review; finding disposition; risk acceptance; ratification decision; final
standard version; release record; successor and deferred-work record.

**Completion evidence:** Formal TSC decision; constitutional and architecture approval; complete
traceability report; conformance evidence; release integrity evidence; published limitations.

**Exit criteria:** AIOS v1.0 status is changed only by the authorized authority and all mandatory evidence
and residual-risk decisions are visible.

**Risks:** Premature ratification; unresolved authority conflict; release status changed without evidence;
future claims exceeding the ratified scope.

**Current status:** Not Started

## 22. Work Package Coverage Validation

Every initial work package maps to an existing responsibility or an approved finding.

| Work package | Existing owner or trigger | Duplicate-work assessment |
|---|---|---|
| WP-001 | Constitution governance and amendment sections; REV-0002-F04; TSC-0001 governance blockers. | Not duplicate; establishes prerequisite authority. |
| WP-002 | Framework §16; REV-0002-F04 and F09; Architectural Dependency Analysis. | Not duplicate; operationalizes authority already described conceptually. |
| WP-003 | TSC-0001 authorized Reference Architecture; REV-0002-F01. | Authorized new specification; no existing owner defines the bounded architecture. |
| WP-004 | Framework §8; REV-0002-F08; TSC-0001 requirements decision. | Controlled requirements asset, not a new framework specification. |
| WP-005 | AIOS-0002; REV-0002-F05 and F18. | Not duplicate; instantiates the Register. |
| WP-006 | Framework §8 and FDR-004; REV-0002-F07. | Not duplicate; produces the required traceability evidence. |
| WP-007 | Framework §10; REV-0002-F01 and F16. | Not duplicate; makes existing profile concepts operational. |
| WP-008 | Constitution evidence sections; Framework §§10, 13, 18; REV-0002-F15. | Not duplicate; strengthens existing evidence ownership. |
| WP-009 | Framework §11 and Constitution §039; REV-0002-F09. | Not duplicate; exercises the review lifecycle. |
| WP-010 | Framework gates; Asset Register release rules; REV-0002-F10 and F18. | Not duplicate; exercises release controls. |
| WP-011 | TSC-0001 required re-review and Framework adoption roadmap. | Not duplicate; final authority decision. |

WP-002 now has a separate normative Governance Authority Inventory. The inventory is not a new
work package and does not duplicate the Constitution or Architecture Framework; it is the controlled
action set from which the existing matrix is derived.

### Removed unnecessary work

The programme intentionally does not include separate work packages for:

- a standalone glossary specification;
- a separate index specification for every asset class;
- a standalone review specification;
- a standalone governance framework;
- automation before semantics are adopted;
- a full Constitution-to-requirements decomposition; or
- future federation, physical action, cryptographic provenance, or advanced graph tooling.

Those concerns already have authoritative owners or are explicitly deferred.

## 23. Milestone Roadmap

```text
M-000  Programme authorization
  |
M-001  Constitutional authority and decision rights
  |
M-002  Bounded Foundations Reference Architecture
  |
M-003  Requirements, Register, traceability, and evidence baseline
  |
M-004  Conformance and governance exercise
  |
M-005  Release rehearsal
  |
M-006  AIOS v1.0 ratification
```

The roadmap is dependency-driven. No milestone changes the authority or release status of AIOS by
itself.

## 24. Programme Summary

| Area | Programme position |
|---|---|
| Objective | Establish AIOS as a governed engineering standard through controlled execution. |
| Current status | WP-001 Approved; WP-002 Approved for baseline control; v0.1.0 Foundations remains NOT READY. |
| Work packages | 11; WP-001 and WP-002 approved for baseline control, WP-003 through WP-011 Not Started. |
| New specification required | One: the bounded Foundations Reference Architecture, already authorized by TSC-0001. |
| Controlled evidence assets | Requirements baseline, Register population, traceability baseline, conformance evidence, governance exercise, release rehearsal. |
| Critical path | WP-001 → WP-002 → WP-003 → WP-004 → WP-006 → WP-008 → WP-007 → WP-010 → WP-011. |
| Parallel work | WP-005 and parts of WP-008 and WP-009 after authority is established. |
| Release condition | All mandatory exit criteria and evidence complete; TSC changes the release decision. |
| Primary programme risk | Governance assets remain non-effective until registration, constitutional bootstrap, authority appointment, and required exercise evidence are complete. |

## 25. Engineering Programme Assessment

### Overall programme maturity

**Programme maturity: 2/5 — defined but not operational.**

AIOS has enough architectural and governance content to define a credible delivery programme. It does
not yet have evidence that the programme controls have been exercised by authorized owners.

### Critical path

The critical path begins with constitutional authority and the Authority Matrix. It then passes through
the Reference Architecture, requirements, traceability, evidence, conformance, release rehearsal, and
ratification.

### Largest delivery risk

The largest delivery risk is **false completion caused by document production without authority and
evidence**. The programme could appear complete while the Constitution remains unratified, ownership
remains implicit, conformance claims remain untested, and release decisions remain unsupported.

### Recommended next executable activity

**WP-003 Foundations Reference Architecture**

WP-001 is an approved and frozen constitutional baseline, and WP-002 is approved for baseline
control. The Matrix and Inventory remain non-effective until registration, constitutional bootstrap,
authority appointment, and required downstream evidence conditions are met. WP-003 remains Not
Started and is not initiated by this programme-status reconciliation.

### Confidence in v1.0 delivery

**Conditional confidence: Medium-low.**

The programme can deliver AIOS v1.0 without architectural drift if:

- WP-001 and WP-002 are completed before downstream authority is assumed;
- the Reference Architecture remains bounded;
- requirements remain limited to v1.0 Foundations;
- the Register and traceability evidence are treated as release controls;
- deferred work is not allowed to enter the v1.0 baseline implicitly; and
- the TSC performs an evidence-based final ratification.

Without those conditions, additional documentation is likely to increase apparent maturity without
increasing engineering control.

**Final programme status:** Draft for Programme and Technical Steering Committee Review  
**Release authority:** Unchanged; AIOS v0.1.0 Foundations remains NOT READY  
**Implementation status:** No software, automation, or code created  
**Commit status:** No commit created
