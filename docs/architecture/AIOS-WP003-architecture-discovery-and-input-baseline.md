# WP-003 Architecture Discovery and Input Baseline

**Work package:** WP-003 — Foundations Reference Architecture  
**Artifact type:** Architecture discovery record  
**Discovery status:** Draft, provisional, non-effective  
**Governed asset identifier:** Not allocated  
**Discovery identifiers:** ARC-IN-001 onward; these identifiers are discovery-local and are not governed asset identifiers  
**Repository:** AIOS  
**Source revision:** 43b137ef261af87edc7d7e34e28acabbb6177e94 (governed committed source baseline)  
**Source-baseline provenance:** At the committed source baseline 43b137e, the WP-003 programme definition in AIOS-PROGRAM-0001 was the earlier committed version. The corrected WP-003 programme definition used during drafting existed as an uncommitted working-tree correction and was not part of that baseline; the working-tree input therefore differs from the committed source baseline in this respect, and no historical fact above is rewritten by this clarification. After the WP-003 remediation is committed, the resulting commit becomes the integrity anchor for the corrected provisional WP-003 inputs.  
**Branch:** main  
**Created:** 2026-08-12  
**Canonical location:** docs/architecture/  
**Authority:** Discovery evidence subordinate to the Constitution, Architecture Framework, and approved governance controls  
**Decision boundary:** This record does not approve, accept, release, or make effective a Foundations Reference Architecture

## 1. Purpose

This record establishes the evidence baseline for WP-003 architecture synthesis. It records what the repository currently authorizes, what conceptual boundaries can be derived from authoritative sources, which relationships must be represented by the final Foundations Reference Architecture, and which questions remain open.

The record is intentionally discovery-only. It does not create the final architecture, allocate a governed architecture identifier, define implementation interfaces, establish conformance, or authorize a release.

The primary sources for this purpose are the Constitution, Architecture Framework, TSC resolution, Authority & Decision Matrix, Governance Authority Inventory, Engineering Asset Register, and Foundations Delivery Plan. Reviews and release records are used as evidence and constraints; they do not become new architecture authority.

## 2. Scope

### 2.1 Included

WP-003 discovery covers:

- the conceptual system boundary of AIOS Foundations;
- candidate architectural responsibilities and boundaries;
- conceptual interfaces and dependency classes;
- authority, trust, data, evidence, human-oversight, security, and privacy boundaries;
- deployment and provider-neutrality assumptions;
- future extension profiles;
- candidate architecture invariants derived from authoritative sources;
- conflicts, gaps, limitations, and open questions that the final architecture must address;
- the architecture views required for synthesis and later review.

### 2.2 Excluded

This record does not own or define:

- the requirements baseline, which is a downstream WP-004 concern;
- the conformance model or conformance claims, which are governed by the Architecture Framework and developed through WP-007;
- the Evidence Model, which is a downstream WP-008 concern;
- governance policy or decision routing, which are governed by the Constitution, Governance Authority Inventory, and Authority & Decision Matrix;
- release procedures or release approval, which remain under release governance and WP-010;
- asset registration or identity allocation, which remain under the Engineering Asset Register and Records/Asset Register Custodian;
- runtime, APIs, storage, deployment topology, providers, models, products, or physical-action implementation;
- a glossary or terminology specification;
- WP-004 through WP-011 execution.

The exclusions are architectural controls. They prevent the discovery artifact from silently taking ownership of downstream work packages or creating a second source of authority.

### 2.3 Lifecycle and effectiveness boundary

The Architecture Framework lifecycle is Draft → Review → Revision → Accepted → Released → Deprecated → Archived. This record is Draft and non-effective. It may support review preparation and provisional traceability, but it cannot be relied upon as normative architecture.

Pre-bootstrap discovery may establish evidence, candidate relationships, and review inputs. It cannot create effective Architecture Authority, constitutional governance, release authority, an effective conformance claim, or a released architecture baseline.

## 3. Repository Source Inventory

The following inventory is based on the repository contents inspected for this phase. The listed classifications are applied in Section 4. Paths are repository-relative.

| Source | Title | Path | Version/status | Authority class | Scope | Precedence | Relevant sections or subjects | Architectural use |
|---|---|---|---|---|---|---|---|---|
| SRC-001 | AIOS Constitution | docs/governance/AIOS-0001-constitution.md | 0.1.0; Draft for Architectural Review; constitutional engineering specification | A — Constitutional authority | AIOS and every conforming component; foundational principles, authority, contracts, security, privacy, oversight, and future expansion | Highest constitutional precedence within declared scope; effective state remains bootstrap-gated | Purpose; principles; §018 Governance; §§020–023 contracts; §§033–035 security, privacy, human oversight; §037 future expansion; §039 Constitutional Review Process | Highest-level architectural constraints, authority boundaries, contracts, safety, privacy, review, and future scope |
| SRC-002 | AIOS Architecture Framework | docs/architecture/AIOS-0000A-architecture-framework.md | 0.1; Draft for Architectural Review; provisional framework | C — Architectural method/authority | How AIOS artifacts are engineered, documented, reviewed, traced, tested, accepted, released, and evolved | Subordinate to the Constitution; controls architecture artifact lifecycle and method | Purpose; artifact taxonomy; lifecycle; metadata; work packages; requirements; traceability; ADRs; conformance; reviews; testing; gates; hierarchy; future evolution | Method, lifecycle, evidence, traceability, review gates, and architecture-asset constraints |
| SRC-003 | AIOS Operating Charter | docs/governance/AIOS-0000-operating-charter.md | Foundational Operating Charter; Draft for TSC Review | B — Governance orientation | Executive purpose, philosophy, operating model, and relationship among AIOS engineering documents | Orientation only; does not override Constitution or Framework | Purpose; design philosophy; architecture at a glance; governance overview; engineering lifecycle; document relationships; future evolution | Executive operating model and conceptual layered system orientation |
| SRC-004 | TSC Resolution of REV-0002 | docs/governance/AIOS-TSC-0001-resolution-rev-0002.md | Official TSC resolution; Pending Implementation; v0.1.0 NOT READY | B — Governance control | Authorization and bounded scope of one Foundations Reference Architecture | TSC authorization within constitutional limits; no architecture content or identifier is created by the resolution | Authorized bounded Foundations Reference Architecture; scope; exclusions; identifier proposal; acceptance boundaries | Explicit authorization and scope ceiling for WP-003 |
| SRC-005 | Authority & Decision Matrix | docs/governance/AIOS-GOV-CORE-000001-authority-and-decision-matrix.md | 0.8.0; Draft for Independent Review; non-effective | B — Governance control | Operational classification and routing of substantive governance decisions | Consumes constitutional authority; subordinate to the Constitution; non-effective until governed lifecycle conditions are met | M-11; M-16; GP-07 Architecture and Lifecycle Governance | Operational routing consumed by architecture work; does not define constitutional authority |
| SRC-006 | Governance Authority Inventory | docs/governance/AIOS-GOV-CORE-000002-governance-authority-inventory.md | 0.4.0; Draft for Independent Review; Registered; non-effective | B — Governance control | Normative inventory of governance actions and their Matrix routes | Governing source for Matrix implementation; subordinate to constitutional authority | G-41; G-43; G-44; G-46; G-48; G-49; G-50 | Normative inventory of governance actions that architecture work must respect |
| SRC-007 | Engineering Asset Register | docs/register/AIOS-0002-engineering-asset-register.md | 0.2.0; Draft for Release Architecture Review | I — Registration/control metadata | Identity, metadata, ownership, registration, relationships, and repository asset control | Authoritative for identity and metadata; not release or architecture approval authority | Identity; metadata authority; registration lifecycle; allocation; architecture index; relationships | Identity, metadata, ownership, registration, and relationship control |
| SRC-008 | Foundations Delivery Plan | docs/operations/AIOS-PROGRAM-0001-foundations-delivery-plan.md | Programme control; WP-003 Not Started in current status table; corrected WP-003 definition present as an uncommitted working-tree correction during drafting (absent from committed source baseline 43b137e; to become committed programme content through the future remediation commit) | D — Programme control | AIOS v1.0 foundations work packages, dependencies, milestones, evidence, and exit criteria | Controls sequencing and work ownership; cannot override constitutional or governance authority | WP-003 scope; dependencies; milestones; M-002; WP-004–WP-011 consumption | Sequencing, deliverables, dependency and downstream-consumption control |
| SRC-009 | Baseline Consolidation Review | docs/reviews/AIOS-ARCH-0001-baseline-consolidation-review.md | Chief Architect review; historical review record | G — Review evidence | Integrated relationships, authority, lifecycle, terminology, and release-consistency findings at the historical review point | Findings constrain later work as evidence; do not silently override current authority | Integrated document relationships; authority, lifecycle, and terminology findings | Historical relationship evidence and unresolved-baseline context |
| SRC-010 | Release Readiness Assessment | docs/reviews/AIOS-REV-0002-release-readiness-assessment.md | Independent review; NOT READY | G — Review evidence | Release-readiness findings and blockers for AIOS v0.1.0 Foundations | Historical independent findings; no direct release authority | RB-P0-03 and related architecture/release blockers | Historical evidence that architecture boundaries and review evidence are release prerequisites |
| SRC-011 | Constitutional Architecture Review | docs/reviews/AIOS-0001-architecture-review.md | Historical architecture review; NOT READY | G — Review evidence | Constitutional architecture consistency, authority, conformance, vocabulary, evidence, security/privacy, and boundaries | Historical findings; no amendment or acceptance authority | Authority; conformance; vocabulary; action authority; evidence; security/privacy; module/interface boundaries | Historical findings that define risks the final architecture must not repeat |
| SRC-012 | Repository Information Architecture & Release Packaging | docs/architecture/AIOS-REL-0001-repository-information-architecture-release-packaging.md | Draft repository engineering specification; architecture status frozen | J — Repository engineering guidance | Repository placement, navigation, and release packaging | Repository guidance; identity remains Register-controlled | Architecture directory; registration; navigation; release packaging | Repository placement and navigation constraints |
| SRC-013 | Root README and indexes | README.md; docs/index/README.md; docs/register/current-inventory.md | Public-facing and index surfaces; v0.1.0 NOT READY | J — Informational | Current scope, navigation, and projected inventory; the inventory page is a view rather than the Register authority | Views are projections; they do not create authority or identity | Current scope; document navigation; current inventory | Discoverability and current-state corroboration; not architectural authority |
| SRC-014 | Release surfaces | releases/v0.1.0-foundations/release-manifest.md and related readiness records | Release package; NOT READY | H — Release/effectiveness input | Release scope, package contents, and readiness state | Release inputs; no release authority is created here | Release scope and readiness; architecture not yet present | Release/effectiveness constraint and downstream consumer |
| SRC-015 | Templates and architecture navigation | templates/architecture/README.md; templates/evidence/README.md; docs/architecture/README.md; docs/governance/README.md | Informational/template surfaces | J — Informational | Expected document roles, shapes, and navigation | Guidance only; no normative content or authority | Expected document roles and navigation | Structural guidance only; not normative content |
| SRC-016 | Initial Constitutional Adoption Instrument | docs/governance/AIOS-BOOT-0001-initial-constitutional-adoption-instrument.md | 0.1.0; Registered; Draft; Not Effective | F — Evidence input | Founding authority, adoption, inaugural TSC appointment, transition, and sunset evidence | Evidence record only; no operative authority or approval before lawful transition | Founding authority, validation, transition, and sunset conditions | Pre-bootstrap limitation and evidence crossing; not an architecture authority |
| SRC-017 | Constitutional and Governance Baseline Freeze Records | docs/governance/AIOS-GOV-CORE-000003-constitutional-baseline-freeze-record.md; docs/governance/AIOS-GOV-CORE-000004-governance-baseline-freeze-record.md | Registered; approved/prepared baseline evidence; non-operative/non-release-authorizing | F — Evidence input | Baseline identity, approval evidence, freeze status, and non-release limitations for WP-001/WP-002 | Baseline evidence freezes a reference state; it does not make constitutional governance operative | Approval disposition; baseline limitations; repository integrity and dependencies | Baseline context and effective-state constraints |

Historical review records are retained as historical evidence. They are not silently reclassified as current source authority.

## 4. Authoritative Source Classification

The repository source classes are applied as follows:

| Class | Meaning | Sources in this discovery |
|---|---|---|
| A | Constitutional authority | SRC-001 |
| B | Governance control | SRC-003, SRC-004, SRC-005, SRC-006 |
| C | Architectural authority | SRC-002; the future WP-003 architecture asset will be classified here only after its own acceptance and registration |
| D | Programme control | SRC-008 |
| E | Requirements input | No separate WP-004 baseline was found; requirements are a downstream input and open discovery concern |
| F | Evidence input | SRC-016, SRC-017, and the evidence relationships defined by SRC-001/SRC-002; no effective Evidence Model is claimed |
| G | Review evidence | SRC-009, SRC-010, SRC-011 |
| H | Release/effectiveness input | SRC-014 and the release/effectiveness portions of SRC-002 and SRC-005 |
| I | Registration/control metadata | SRC-007 only; the current-inventory page in SRC-013 is treated as an informational projection, not the Register authority |
| J | Informational | SRC-012, SRC-013, and SRC-015 where they provide navigation rather than authority |

Precedence is determined by authority, scope, lifecycle state, and effective date. Repository location does not itself confer authority. The final architecture must therefore cite source authority explicitly rather than relying on folder placement or document title.

## 5. Architecture Input Register

The following discovery register normalizes material inputs. ARC-IN identifiers are local to this artifact and must not be used as governed asset identifiers.

| Input ID | Source / section | Input type | Authority | Architectural implication | Required treatment | Boundary classification | Status/confidence | Downstream consumer | Traceability target | Open issue |
|---|---|---|---|---|---|---|---|---|---|---|
| ARC-IN-001 | SRC-001, Purpose and scope | Constitutional scope | A | Architecture must serve AIOS and conforming components across deployment contexts | Establish context and scope view | System | High | WP-004, WP-007 | Architecture scope and conformance scope | Exact component scope remains to be bounded |
| ARC-IN-002 | SRC-001, core principles | Constitutional invariants | A | Human agency, evidence, least authority, modularity, observability, reversibility, fail-safe behaviour, privacy, security, evaluation, and open evolution constrain design | Derive candidate invariants and falsification tests | Authority, safety, evidence | High | WP-004, WP-006, WP-007, WP-008 | Invariant register and requirements traceability | Some terms need cross-document normalization |
| ARC-IN-003 | SRC-001, §018 Governance | Constitutional authority | A | Architecture cannot amend the Constitution, ratify v1.0, or accept reserved critical risk | Map authority boundaries and terminal failure states | Authority | High | WP-006, WP-007, WP-009, WP-011 | Authority boundary view | Effective delegation depends on bootstrap transition |
| ARC-IN-004 | SRC-001, bootstrap provisions | Constitutional establishment | A | Pre-bootstrap material may be evidenced and reviewed but cannot become effective architecture | Mark discovery and synthesis as provisional until transition | Lifecycle, authority | High | WP-009, WP-011 | Lifecycle/effectiveness view | Bootstrap evidence has not been executed |
| ARC-IN-005 | SRC-001, §§020–023 contracts | Contract model | A | Modules, agents, workflows, and interfaces require explicit responsibility, authority, and evidence semantics | Define conceptual contract boundaries without implementation protocols | Interface, responsibility | High | WP-004, WP-006, WP-007 | Component/interface views | Contract granularity is unresolved |
| ARC-IN-006 | SRC-001, §§033–035 | Security, privacy, human oversight | A | Security/privacy trust transitions and human action boundaries are architectural concerns | Represent boundaries and delegated downstream ownership | Trust, data, human | High | WP-007, WP-008, WP-009 | Security/privacy/evidence/oversight views | Control detail remains outside WP-003 |
| ARC-IN-007 | SRC-001, §037 | Future expansion | A | Runtime, provider, physical-action, and enterprise capabilities must extend Foundations without silently changing its invariants | Define future profiles as extension boundaries | Future profile | High | WP-004, WP-007 | Future-profile view | Profile contracts are not yet defined |
| ARC-IN-008 | SRC-001, §039 | Constitutional review | A | Review produces findings and evidence; it does not itself approve, amend, release, or accept risk | Keep review, evidence, and authority separate | Review, evidence | High | WP-006, WP-008, WP-009, WP-011 | Review/evidence/authority views | Review-to-acceptance handoff needs evidence |
| ARC-IN-009 | SRC-002, Purpose and responsibilities | Framework boundary | C | WP-003 is an architecture artifact, not a runtime, product, or implementation specification | Maintain explicit exclusions | Scope | High | All downstream WPs | Scope and exclusion record | None blocking discovery |
| ARC-IN-010 | SRC-002, lifecycle and metadata | Lifecycle metadata | C | Architecture state changes require authority, evidence, version, findings, reason, and next review/expiry | Include lifecycle state and transition evidence in the final architecture | Lifecycle | High | WP-005, WP-006, WP-010 | Lifecycle view and asset metadata | Asset identifier is unallocated |
| ARC-IN-011 | SRC-002, requirements and traceability | Traceability model | C | Claims must be bidirectionally traceable through requirements, decisions, architecture, evidence, review, risk, and release | Design traceability anchors and source/consumer relationships | Evidence, control | High | WP-004, WP-006, WP-008, WP-010 | Dependency and traceability views | WP-004 baseline does not yet exist |
| ARC-IN-012 | SRC-002, conformance and review gates | Conformance/review input | C | Architecture must provide bounded, inspectable material for later conformance and independent review | Separate architecture content from conformance and review disposition | Review, conformance | High | WP-007, WP-009, WP-010 | Required views and acceptance evidence | No conformance claim is permitted now |
| ARC-IN-013 | SRC-002, governance hierarchy | Authority hierarchy | C | Interim administration may manage records/reviews but cannot create constitutional or conformance authority | Preserve least authority in architecture workflow | Authority | High | WP-005, WP-006, WP-009 | Authority boundary view | Permanent Architecture Authority remains unrecorded |
| ARC-IN-014 | SRC-003, Architecture at a Glance and document relationships | Operating model | B | AIOS spans intent, method, asset control, architecture/contracts, evidence/release, and operation/learning concerns | Use layers as conceptual orientation, not as a new normative architecture | Conceptual model | Medium | WP-004, WP-006 | Context and responsibility views | Layer terminology needs normalization |
| ARC-IN-015 | SRC-004, authorized WP-003 scope | TSC scope authorization | B | Final architecture is bounded to Foundations scope, boundaries, interfaces, neutrality, oversight, security/privacy, and future profiles | Treat as hard scope ceiling | Scope | High | WP-003 | Scope and view list | Proposed identifier remains unallocated |
| ARC-IN-016 | SRC-005, M-11 and GP-07 | Architecture decision route | B | Architecture decisions and migrations have one primary route and cannot bypass constitutional precedence | Consume route; do not redefine it | Authority, lifecycle | High | WP-006, WP-009, WP-011 | Authority and lifecycle views | Effective Architecture Authority is not active |
| ARC-IN-017 | SRC-006, G-41/G-49/G-50 | Governance action inventory | B | Architecture boundary decisions, migration, and Framework amendments have known governance classifications | Map architecture outputs to G/M identifiers | Governance boundary | High | WP-006, WP-009, WP-011 | Decision traceability | Some actions remain deferred or partially operational |
| ARC-IN-018 | SRC-007, identity and registration lifecycle | Registration control | I | The final architecture cannot self-allocate its identifier; registration and metadata are separate from technical approval | Leave identifier unallocated and mark provisional | Registration | High | WP-005 | Asset identity and registration | Custodian allocation is pending |
| ARC-IN-019 | SRC-008, WP-003 definition and dependency graph | Programme dependency | D | WP-003 precedes requirements, traceability, conformance, evidence, exercises, release rehearsal, and ratification | Produce outputs consumable at appropriate maturity gates | Programme | High | WP-004–WP-011 | Downstream matrix | Current status table remains Not Started by design |
| ARC-IN-020 | SRC-009–SRC-011, historical findings | Review evidence | G | Missing boundaries, vocabulary, authority, evidence, and security/privacy treatment are known failure modes | Address or explicitly record each as a discovery input | Risk/review | High | WP-003, WP-009, WP-010 | Conflict/gap register | Historical findings cannot be rewritten |
| ARC-IN-021 | SRC-012, architecture repository layout | Repository control | J/I | Architecture records belong under docs/architecture while identity remains Register-controlled | Use canonical path and navigation | Repository | Medium | WP-005, maintainers | Asset navigation | Current architecture index is minimal |
| ARC-IN-022 | SRC-013–SRC-014, README/index/release | Public/release state | J/H | Repository and release surfaces state v0.1.0 Foundations is NOT READY and architecture is not released | Preserve non-release status in all outputs | Release | High | WP-010, WP-011 | Release/effectiveness view | No contradiction found |
| ARC-IN-023 | SRC-015, templates and navigation | Informational structure | J | Templates and READMEs guide contributors but cannot define architecture authority | Use only for navigation and document-shape cues | Documentation | Medium | WP-005, contributors | Repository traceability | Template coverage is incomplete |
| ARC-IN-024 | SRC-016, bootstrap evidence boundary | Founding evidence | F | No architecture can become effective before constitutional transition evidence exists | Record pre-bootstrap limits and fail-closed behaviour | Evidence, authority | High | WP-009, WP-011 | Effectiveness boundary | Bootstrap has not been executed |

## 6. System Boundary

### 6.1 AIOS Foundations is

On current evidence, AIOS Foundations is a technology-neutral conceptual architecture and engineering boundary model for systems that use AI-assisted capabilities in decision or execution workflows. The architecture is expected to explain:

- how intent and constitutional invariants constrain the system;
- how governance and delegated authority constrain decisions;
- how conceptual components and contracts are separated;
- how requirements, architecture, evidence, conformance, release, and operation relate without sharing authority;
- how humans, AI components, external systems, and future profiles interact across trust and action boundaries;
- how security, privacy, reversibility, observability, and fail-closed behaviour are preserved;
- how future runtime, provider, physical-action, and enterprise profiles can extend Foundations.

This is a conceptual boundary, not a claim that a runtime or implementation already exists.

### 6.2 AIOS Foundations is not

| Exclusion | Reason | Evidence |
|---|---|---|
| Requirements baseline | Requirements need their own stable source, verification/validation ownership, and acceptance route | SRC-002, requirements and traceability |
| Conformance model or claim | Conformance is a bounded claim against a named profile and requires independent evidence | SRC-002, conformance |
| Evidence Model | Evidence ownership, schemas, retention, and operational production are downstream WP-008 concerns | SRC-001 §039; SRC-002 evidence/review gates; SRC-008 WP-008 |
| Governance policy or routing | Constitutional and operational authority already belong to SRC-001, SRC-005, and SRC-006 | SRC-001 §018; SRC-005; SRC-006 |
| Release procedure | Release state and approval are controlled by release authority and WP-010 | SRC-002 gates; SRC-005 M-16; SRC-008 |
| Asset registration | Identity allocation and metadata authority belong to the Register Custodian | SRC-007 |
| Runtime or APIs | Implementation protocols would prematurely constrain provider and deployment neutrality | SRC-002 Purpose; SRC-004 scope |
| Storage or deployment topology | No authoritative source selects infrastructure; such choices belong to later profiles or implementations | SRC-001 scope; SRC-002 Purpose |
| Providers or models | The Constitution requires model/provider neutrality | SRC-001 constraints; SRC-002 Purpose |
| Product or UI design | Product decisions are not required to define the Foundations engineering boundary | SRC-002 Purpose; SRC-004 scope |
| Physical action implementation | Physical-action capability is a future profile and requires separate safety and authority evidence | SRC-001 §037; SRC-004 future profiles |

## 7. Conceptual Architecture Candidates

The following candidates are discovered concepts, not approved components. A candidate may be represented as a layer, boundary, responsibility, contract, or relationship in the final architecture. It must not be promoted to an implementation module without an approved downstream decision.

| Candidate | Responsibility | Inputs | Outputs | Dependencies | Trust/authority boundary | Evidence relationship | Classification | WP-003 treatment | Source |
|---|---|---|---|---|---|---|---|---|---|
| CAND-01 Intent and invariant boundary | Preserve declared purpose, constitutional constraints, and non-negotiable principles | Charter intent; Constitution principles; system context | Constraints and invariant candidates | Constitution; operating model | Constitutional authority → architecture | Source and rationale must remain traceable | Architecture candidate | Include as conceptual boundary | SRC-001; SRC-003 |
| CAND-02 Governance and authority boundary | Represent how decisions are routed and where architecture authority stops | Constitution; Matrix; Inventory | Authority boundary references and decision relationships | WP-001; WP-002; effective delegation | Constitutional/TSC/Architecture Authority boundaries | Governance evidence is consumed, not produced here | Governance concern | Include boundary only; no routing redesign | SRC-001; SRC-005; SRC-006 |
| CAND-03 Contract and responsibility boundary | Separate module, agent, workflow, and interface responsibilities | Constitutional contracts; candidate system context | Contract responsibility map | Constitution §§020–023; requirements later | Authority and trust are explicit at contract edges | Contract rationale and review evidence | Architecture candidate | Include at conceptual level | SRC-001; SRC-002 |
| CAND-04 Requirements boundary | Receive stable requirements and expose architectural constraints | WP-004 requirements baseline | Satisfies/constrains relationships | WP-004 | Requirements do not approve architecture | Traceability crosses into requirements | Requirements concern | Define interface to WP-004 only | SRC-002; SRC-008 |
| CAND-05 Evidence and provenance boundary | Preserve source, transformation, review, reliance, and record relationships | Evidence from sources, processes, and reviewers | Traceable evidence references | WP-008; Framework evidence gates | Evidence does not become authority | Evidence crossing must be inspectable and immutable where required | Evidence concern | Define boundary only; do not design model | SRC-001 §039; SRC-002 |
| CAND-06 Conformance boundary | Receive architecture and evidence inputs for bounded conformance assessment | Architecture, requirements, verification, validation, risks | Conformance disposition | WP-007; M-15 | Conformance remains independent from architecture and release | Claim and evidence must be linked | Downstream concern | Define prerequisite relationship | SRC-002; SRC-005 |
| CAND-07 Release boundary | Receive accepted architecture, conformance, evidence, and risk dispositions | Released/effective assets; conformance; evidence | Release state and release record | WP-010; M-16 | Release authority cannot replace conformance or constitutional authority | Release record must cite evidence | Downstream concern | Define gate relationship | SRC-002; SRC-005; SRC-008 |
| CAND-08 Human oversight and consequential-action boundary | Identify where human observation, review, approval, execution, override, or action is required | System outputs; risk and authority context | Human decisions or authorized actions | Constitution; security/privacy; future profiles | AI output is not human approval; consequential action remains bounded | Human decision and action evidence must be recorded | Architecture candidate | Include explicit boundary | SRC-001 §§002, 035 |
| CAND-09 Security and privacy boundary | Identify trust transitions and protection responsibilities | Data, identities, authority, external/provider inputs | Security/privacy constraints and evidence relationships | Constitution; Framework; later profiles | External/provider inputs are not trusted merely by origin | Security/privacy findings cross into review and conformance | Architecture candidate | Include boundaries and ownership | SRC-001 §§033–034; SRC-002 |
| CAND-10 Operational and learning boundary | Relate operation, feedback, evaluation, and future improvement to Foundations | Runtime/evaluation evidence | Future changes and evidence | Future profiles; WP-008; WP-009 | Operational evidence cannot silently amend architecture | Lessons and findings require controlled change | Future/profile concern | Record extension point only | SRC-003; SRC-001 §037 |

No candidate in this table creates a new authority, lifecycle, specification, or governed asset.

## 8. Interface Discoveries

These are conceptual interfaces. They are not REST APIs, database schemas, SDKs, protocols, or vendor-specific contracts.

| Interface | Source | Destination | Purpose | Information exchanged | Authority implication | Trust implication | Evidence implication |
|---|---|---|---|---|---|---|---|
| IF-01 Intent/invariants → architecture | Constitution/Charter | Foundations architecture | Constrain purpose and design | Intent, principles, invariants, exclusions | Architecture cannot override constitutional authority | Source is authoritative; interpretation must be bounded | Source clause and design rationale required |
| IF-02 Governance route → architecture decision | Matrix/Inventory | Architecture lifecycle/decision record | Select one route for architecture action | Decision class, authority, reviewers, evidence, appeal | Architecture consumes M-11/GP-07; it does not redefine it | Authority state and effective delegation must be verified | Decision record links to evidence and source action |
| IF-03 Architecture → requirements | Foundations architecture | WP-004 | Expose constraints and required capabilities | Responsibilities, contracts, boundaries, invariants | Requirements approval remains separate | Requirements are not inferred as authority | Derives-from/satisfies/constrains links |
| IF-04 Architecture → asset registration | Foundations architecture | Asset Register/WP-005 | Establish identity and metadata inputs | Title, owner, version, lifecycle, dependencies, scope | Register Custodian allocates identity | Registration does not approve technical content | Registration record links to architecture version and approval evidence |
| IF-05 Architecture → traceability | Foundations architecture | WP-006 | Establish architecture-side trace anchors | Source, requirement, decision, review, evidence, release relations | Traceability records are not approvals | Links must identify authoritative origin | Bidirectional traceability required |
| IF-06 Architecture → conformance | Foundations architecture | WP-007/M-15 | Provide bounded architecture material for later claim assessment | Scope, invariants, exclusions, contracts, risks, evidence needs | Conformance remains independent | Claim scope must not exceed architecture scope | Verification/validation evidence and exceptions required |
| IF-07 Architecture → evidence | Foundations architecture | WP-008 | Identify evidence required to establish design and lifecycle properties | Evidence types, origin, review, reliance, retention assumptions | Evidence cannot approve architecture | Evidence provenance and immutability are explicit | Evidence model later owns operational schema/production |
| IF-08 Architecture → governance exercise | Foundations architecture | WP-009 | Exercise authority/lifecycle boundaries | Decision scenarios, expected routes, failure cases | WP-009 produces exercise evidence; it does not accept architecture | Exercise evidence is independent of design claim | Findings and dispositions are recorded |
| IF-09 Architecture → release rehearsal | Foundations architecture | WP-010/M-16 | Test release inputs and gate ordering | Accepted/released artifacts, conformance, evidence, risks | Release authority remains separate | Release cannot bypass conformance or constitutional status | Rehearsal record cites gate evidence |
| IF-10 Architecture → ratification | Foundations architecture | WP-011/TSC | Provide final architecture baseline for ratification decision | Version, review disposition, evidence, traceability, open risks | TSC ratification remains authoritative | No pre-bootstrap artifact can self-authorize | Ratification evidence and effective date required |
| IF-11 Human ↔ AIOS conceptual boundary | Constitution/Charter | Human actors and system capabilities | Distinguish observation, review, approval, execution, override, and consequential action | Outputs, uncertainty, evidence, decision context, action request | AI output cannot substitute for human authority where required | Human and system trust roles differ | Human decision/action records are required where applicable |
| IF-12 External system/provider → AIOS | Constitution constraints | Foundations boundary | Admit external data, capabilities, or provider services without assuming authority | Inputs, outputs, provenance, capability and limitation metadata | External/provider presence does not grant decision authority | External input is untrusted until bounded and evaluated | Origin, transformation, and reliance must be recorded |

## 9. Dependency Discoveries

### 9.1 Dependency register

| Dependency | Source | Destination | Direction | Reason | Blocking status | Timing | Acceptance impact | Release impact |
|---|---|---|---|---|---|---|---|---|
| DEP-01 | WP-001 constitutional baseline | WP-003 | Constitution → architecture | Architecture must respect constitutional authority, bootstrap state, and review boundaries | Blocks normative acceptance; not discovery drafting | Pre-bootstrap and post-bootstrap | No effective M-11 acceptance before valid authority | Blocks released architecture |
| DEP-02 | WP-002 Matrix/Inventory | WP-003 | Governance → architecture | Architecture decisions must enter exactly one operational route | Blocks approval if route cannot be selected; does not block recording candidates | Pre-bootstrap control plane; effectiveness gated | M-11 and lifecycle evidence required | Blocks release if route bypassed |
| DEP-03 | Framework vocabulary/lifecycle | WP-003 | Framework → architecture | Artifact status, metadata, transitions, and evidence must be deterministic | Blocking for synthesis quality if unresolved terms alter meaning | All stages | Prevents false acceptance/release | Prevents valid release metadata |
| DEP-04 | TSC authorization | WP-003 | TSC → architecture | Establishes the permitted scope of one bounded architecture specification | Blocks work outside scope | Pre-bootstrap authorization | Scope review gate | Release scope must match authorization |
| DEP-05 | WP-003 output | WP-004 | Architecture → requirements | Requirements baseline needs architecture constraints and responsibilities | Blocks requirements acceptance | Post-discovery | Requirements traceability depends on it | Release cannot claim complete baseline |
| DEP-06 | WP-003 output | WP-006 | Architecture → traceability | Traceability baseline needs stable architecture relationships | Blocks complete traceability | Post-synthesis | Architecture links required | Release evidence incomplete without it |
| DEP-07 | WP-003 output | WP-007 | Architecture → conformance | Conformance needs bounded architecture scope, invariants, and exclusions | Blocks conformance claim | Post-acceptance | M-15 requires named profile and evidence | Release gate depends on disposition |
| DEP-08 | WP-003 output | WP-008 | Architecture → evidence | Evidence Model needs evidence obligations and provenance boundaries | Blocks evidence completeness | Post-synthesis | Evidence ownership and verification depend on it | Release evidence incomplete without it |
| DEP-09 | WP-003 output | WP-009 | Architecture → governance exercise | Exercises require candidate routes, lifecycle transitions, and failure cases | Blocks exercise completeness | Review Ready onward | Exercise evidence supports constitutional readiness and governance confidence | Indirect release prerequisite |
| DEP-10 | WP-003 output | WP-010 | Architecture → release rehearsal | Release rehearsal must know architecture scope and gate dependencies | Blocks accurate rehearsal | Post-acceptance | M-16 cannot assess unbounded asset | Direct release impact |
| DEP-11 | WP-003 output | WP-011 | Architecture → ratification | Ratification needs a complete, reviewed, registered architecture baseline | Blocks ratification | Post-bootstrap and after evidence | TSC cannot ratify absent evidence | v1.0 cannot be ratified |
| DEP-12 | Asset Register metadata | WP-003 acceptance | Register → architecture | Architecture identity, owner, version, and relationships require controlled registration | Blocks accepted identity; not discovery content | Registration before acceptance/release | Prevents self-allocation and unregistered acceptance | Release package requires registered asset |
| DEP-13 | WP-009 evidence | WP-001/WP-011 | Exercise → constitutional readiness/ratification | Governance exercise produces operational evidence; it does not approve architecture | Blocks constitutional readiness if required evidence is absent | Post-bootstrap transition | Supports transition and ratification | Blocks v1.0 ratification |
| DEP-14 | WP-004/WP-006/WP-007/WP-008 | WP-010 | Downstream baselines → release rehearsal | Release rehearsal requires requirements, traceability, conformance, and evidence inputs | Blocks rehearsal quality | Post-acceptance | Gate evidence must be present | Direct release impact |
| DEP-15 | External/provider/future profiles | Future architecture profiles | External → profile | Future deployments may add constraints without changing Foundations invariants | Non-blocking for Foundations | Future | Profile acceptance requires separate scope | Future release/profile only |

### 9.2 Dependency ordering

The dependency order is:

Constitution and bootstrap state → Architecture Framework and governance control plane → WP-003 discovery and synthesis → WP-004/WP-006/WP-007/WP-008 → WP-009 evidence and exercises → WP-010 rehearsal → WP-011 ratification.

WP-005 registration is a control dependency that may be used provisionally during drafting, but accepted or released architecture must be registered under the Asset Register lifecycle.

### 9.3 Cycle analysis

No structural cycle was discovered. The apparent relationship between architecture, evidence, conformance, release, and ratification is a staged dependency, not a circular approval path:

- architecture defines what evidence and conformance must address;
- evidence and conformance provide inputs to release;
- release rehearsal verifies ordering;
- ratification occurs only after required evidence and authority conditions.

The programme status table still records WP-003 as Not Started while this execution task begins discovery. That is a programme-status observation, not a dependency cycle. The exact phrase “READY FOR WP-003 IMPLEMENTATION” is not present, but the corrected WP-003 definition and task authorization permit this non-effective phase.

## 10. Authority Boundaries

WP-003 consumes authority; it does not create, delegate, exercise, or replace authority.

| Authority or role | Relevant scope | WP-003 dependency | What WP-003 cannot control | Evidence crossing the boundary | Failure behaviour if unavailable |
|---|---|---|---|---|---|
| Constitutional Authority | Constitutional meaning, amendments, reserved decisions, bootstrap/transition | Constitutional constraints and valid state | Cannot amend, reinterpret beyond bounded scope, or override | Constitutional source, review and transition evidence | Architecture remains provisional and cannot become effective |
| Technical Steering Committee | Constitutional stewardship, reserved decisions, ratification, release authority where assigned | TSC scope authorization and later ratification | Cannot be replaced by architecture drafting | TSC resolution, decision records, ratification evidence | No ratification; work remains draft |
| Architecture Authority / M-11 | Architecture boundary, interface, migration, architecture decision route | Required for normative architecture acceptance | No effective authority is assumed or self-created | Delegation, review disposition, acceptance evidence | No normative acceptance; fail closed |
| Conformance Authority / M-15 | Conformance disposition against a named profile | Later conformance input | Cannot be replaced by architecture or release | Profile, verification/validation evidence, exceptions | No conformance claim |
| Release Authority / M-16 | Release state and release decision | Later release gate | Cannot approve architecture or conformance by substitution | Release record and gate evidence | No release or restoration |
| Independent Review Authority | Independent findings and disposition | Discovery and later architecture review | Cannot approve architecture, create authority, or accept risk | Review scope, evidence, findings, disposition | Findings remain unresolved; acceptance cannot proceed |
| Architecture Review Authority | Technical architecture review | Review of material/cross-domain architecture | Cannot replace the acceptance authority | Technical review record | Review gate fails closed |
| Records / Asset Register Custodian | Identity, metadata, registration, records | Registration and metadata | Cannot approve technical architecture by registration | Registration record, version, owner, relationships | Asset remains unregistered/provisional |
| WP-009 exercise owner | Governance exercise execution and operational evidence | Exercises consume architecture routes | Cannot accept WP-003 or change governance | Exercise scenarios, evidence, findings | Exercise incomplete; constitutional/readiness evidence absent |

No candidate component, interface, view, or work package in this record has authority to amend the Constitution, approve conformance, approve release, allocate a governed identifier, or ratify AIOS.

## 11. Trust Boundaries

| Boundary | Trusted relationship | Untrusted or limited element | Required architecture treatment | Source |
|---|---|---|---|---|
| Human → AIOS | Human provides intent, review, decision, or authorized action as defined by context | AI output is not human approval | Distinguish human authority and system assistance | SRC-001 core principles and §035; SRC-003 |
| AIOS → human | AIOS provides outputs, uncertainty, provenance, and decision context | Outputs may be incomplete, uncertain, or wrong | Preserve uncertainty, evidence, and reviewability | SRC-001 truth/evidence principles |
| Authority → system | Valid authority constrains actions within scope | Unrecorded or expired authority | Validate scope, delegation, state, and evidence before relying on authority | SRC-001 §018; SRC-005 |
| Evidence → decision | Evidence informs review and decision | Evidence is not itself authority | Keep evidence origin, transformation, review, and reliance distinct from decision authority | SRC-001 §039; SRC-002 evidence/review gates |
| External system → AIOS | External systems may provide bounded data or capabilities | Origin does not establish trust or decision authority | Record origin, limitations, validation, and trust transition | SRC-001 security/privacy; SRC-002 contracts |
| Provider → AIOS | Provider may supply a replaceable capability | Provider/model/cloud choice is not a constitutional or governance authority | Keep provider boundary replaceable and profile-specific | SRC-001 constraints; SRC-002 Purpose |

## 12. Data Boundaries

The repository supports a conceptual data boundary model but does not define a storage schema or data-retention policy.

| Data class | Origin | Responsibility at boundary | Transformation | Destination | Provenance and visibility | Sensitivity/retention |
|---|---|---|---|---|---|---|
| Intent and constraints | Human, organization, Constitution, Charter | Architecture and requirements must preserve meaning and scope | Interpretation into constraints and requirements | Architecture, requirements, governance decisions | Origin and interpretation remain traceable; human-visible where decision-relevant | Sensitivity is context-dependent; no universal retention rule is defined |
| AI/system output | AI capability or implementation profile | System must expose uncertainty and limitations | Generation, evaluation, aggregation, or presentation | Human review, evidence, workflow | Output provenance and uncertainty are required | Data sensitivity is profile/context dependent |
| Governance decision record | Authorized decision route | Authority and records roles preserve decision boundary | Classification, review, decision, appeal, registration | Register, traceability, release/evidence records | Decision authority, evidence, date, state, and rationale are visible to authorized consumers | Retention follows governed record rules; no new rule is created here |
| Evidence record | Source, reviewer, exercise, implementation, or evaluation | Evidence owner preserves origin and integrity | Collection, transformation, review, disposition | Decision, traceability, conformance, release | Reliance and limitations must be explicit | Immutability/history applies where required by governing source |
| External/provider data | External system or provider | System boundary validates and bounds use | Ingestion, validation, normalization, or inference | System capability, human, evidence | Origin and trust status must remain visible | Provider-specific sensitivity and retention remain downstream |

Consequential-use authority is not inferred from data ownership. A party that supplies data or a model does not automatically gain authority to approve, release, or execute a consequential action.

## 13. Evidence Boundaries

This section identifies evidence relationships without creating WP-008’s Evidence Model.

| Evidence stage | Origin | Transformation/review | Permitted reliance | Authority boundary | Historical treatment |
|---|---|---|---|---|---|
| Source evidence | Constitution, Framework, governance, requirements, review, or external source | Source identification and scope check | Supports discovery claim if accurately cited | Source does not transfer authority to the discovery record | Historical source remains immutable |
| Discovery evidence | Repository inspection and normalized input register | Analyst classification and cross-reference | Supports candidate architecture synthesis | Discovery author cannot approve final architecture | Record is provisional and versioned |
| Design evidence | Final architecture rationale, views, constraints, and decisions | Architecture review and independent review | Supports M-11 acceptance when authority/evidence conditions are met | Reviewers provide findings; acceptance authority decides | Corrections are controlled revisions/addenda |
| Exercise evidence | WP-009 scenarios, governance exercises, and operational records | Exercise review and findings disposition | Supports constitutional/readiness and operational governance assessment | Exercise owner cannot accept architecture | Records remain traceable and immutable after approval |
| Conformance evidence | WP-007 profile, verification, validation, security/privacy/risk evidence | Independent conformance assessment | Supports bounded conformance claim only | Conformance authority remains independent | Claim must identify version, scope, limitations, exceptions |
| Release evidence | WP-010 rehearsal and release gate records | Release review and decision | Supports release state transition | Release authority cannot substitute for conformance or constitutional authority | Release record references exact versions and evidence |
| Ratification evidence | TSC decision and complete baseline evidence | Constitutional and governance verification | Supports v1.0 ratification | TSC/constitutional route remains authoritative | Ratification record is immutable historical authority |

Evidence is never treated as self-authenticating authority. Each transition must identify its source, owner, reviewer, decision authority, scope, and limitations according to the Architecture Framework and applicable governance route.

## 14. Human Oversight Boundaries

The current sources require explicit separation of human authority from automated assistance. They do not specify a user interface or a universal human-in-the-loop pattern.

| Activity | Human role discovered | Automated role permitted | Boundary condition | Evidence expected | Source |
|---|---|---|---|---|---|
| Observe | Inspect outputs, uncertainty, provenance, state, and risks | Collect and present information | Observation does not equal approval | Observation/review context where consequential | SRC-001 §035; SRC-002 |
| Review | Assess evidence, findings, alternatives, risks, and limitations | Assist analysis and comparison | Review must not silently become decision authority | Review record and conflicts | SRC-001 §039; SRC-002 reviews |
| Approve | Exercise an assigned constitutional/governance/architecture/release authority | Prepare inputs only | Authority must be routed and evidenced | Decision record, authority, evidence, date, scope | SRC-001 §018; SRC-005 |
| Execute | Perform an authorized engineering or operational action | Automate only within assigned authority and constraints | Execution cannot expand authority | Action and result evidence where required | SRC-001 least authority/reversibility; SRC-003 operating model |
| Override or stop | Use a bounded override, stop, rollback, or emergency containment mechanism when authorized | Detect uncertainty, failure, or threshold conditions | Emergency containment cannot renew itself or create durable release authority | Trigger, scope, expiry, action, and result evidence | SRC-001 §018; SRC-005 GP-02 |
| Consequential action | Human or authorized system performs an externally consequential action | Automation may assist or execute only within a future profile’s boundaries | Human agency, safety, and authority boundaries must remain explicit | Action authorization, evidence, and outcome | SRC-001 principles and §035; SRC-004 future profiles |

WP-003 does not decide which UI, workflow engine, or runtime mechanism implements these boundaries.

## 15. Security Boundaries

| Boundary | Information or capability crossing | Trust transition | Control objective | Authority dependency | Downstream owner | Source |
|---|---|---|---|---|---|---|
| External input → AIOS | Data, instructions, capability responses | External/untrusted to bounded system input | Validate origin, scope, integrity, and limitations before reliance | Architecture and security/privacy authority | WP-007/WP-008 and future profiles | SRC-001 §§033–034; SRC-002 |
| Provider capability → AIOS | Model/service output or execution capability | Replaceable provider to system capability | Preserve provider neutrality, uncertainty, observability, and least authority | Architecture boundary and profile authority | WP-007 and implementation profiles | SRC-001 constraints; SRC-002 |
| AI output → human decision | Recommendation, classification, plan, or action proposal | Automated output to human judgment | Prevent output from being treated as authority without review | Human/governance authority | WP-008/WP-009 and future profiles | SRC-001 §§002, 035 |
| Evidence → governance decision | Claims, findings, validation, and risk evidence | Evidence to authorized decision | Verify provenance, scope, completeness, and limitations | Applicable Matrix route | WP-006/WP-008/WP-009 | SRC-001 §039; SRC-005 |
| Architecture → release | Architecture baseline and acceptance evidence | Technical design to release state | Prevent release without required acceptance and conformance | M-11, M-15, M-16 | WP-010 | SRC-002 gates; SRC-005 |

The final architecture should define security boundaries and control objectives at this level. It must not invent encryption, identity-provider, network, infrastructure, or vendor controls without an authorized downstream scope.

## 16. Privacy Boundaries

| Boundary | Privacy concern | Architectural treatment | Authority dependency | Downstream owner | Source |
|---|---|---|---|---|---|
| Human/user data → AI capability | Collection and use may exceed stated purpose | Preserve purpose, minimization, provenance, and visibility boundaries | Privacy/security authority and applicable governance route | WP-007/WP-008 and future profiles | SRC-001 §034 and privacy-by-design principle |
| External/provider processing → AIOS | Data may cross organizational or deployment boundaries | Keep provider/deployment choices neutral; expose processing boundary and limitations | Architecture scope and privacy review | WP-007 and profile/implementation owners | SRC-001 constraints; SRC-002 |
| AIOS record → human/organization | Sensitive decision context may be disclosed or retained | Define authorized visibility and traceability needs without selecting storage policy | Records and privacy authority | WP-008 and operations/profile owners | SRC-001 §034; SRC-007 |
| Evidence/review → release or ratification | Evidence may contain sensitive information while needing auditability | Separate evidence integrity from unrestricted disclosure; define controlled access as a later concern | Release, records, privacy/security authorities | WP-008/WP-010/WP-011 | SRC-001 §§034, 039; SRC-002 |

No universal retention period, consent mechanism, data classification scheme, or vendor control is authorized by this discovery record.

## 17. Deployment and Provider Neutrality

### 17.1 Discovered constraints

The Constitution and Architecture Framework require technology, model, vendor, language, and deployment neutrality. They expressly contemplate local, hosted, offline, online, interactive, batch, and embedded contexts. The repository does not select a cloud, provider, model family, storage technology, runtime, network topology, or enterprise platform.

These are architecture constraints:

- conceptual responsibilities must not depend on a particular provider or model;
- authority, evidence, safety, privacy, and release boundaries must remain valid across deployment contexts;
- provider and runtime capabilities must be replaceable behind bounded contracts;
- deployment-specific assumptions must be declared by a future profile or implementation;
- implementation convenience must not become constitutional or foundational architecture.

### 17.2 Assumptions and unresolved items

| Item | Classification | Treatment |
|---|---|---|
| Local and hosted deployments | Architecture constraint | Foundations must remain valid for both where the same authority and evidence boundaries apply |
| Offline and online operation | Architecture constraint | Connectivity cannot be assumed for authority or evidence validation without explicit profile treatment |
| Multiple providers/models | Architecture constraint | Provider/model identity is implementation/profile metadata, not architecture authority |
| Embedded and enterprise contexts | Architecture assumption | Final architecture should define extension points and required profile declarations |
| Runtime, storage, network, deployment topology | Downstream implementation/profile | Excluded from WP-003 unless required to define a conceptual boundary |
| Provider-specific safety, privacy, or data controls | Unresolved downstream concern | Must be addressed by conformance/profile/evidence work, not silently added here |

## 18. Future Profiles

Foundations should provide stable extension boundaries without incorporating future implementations into the current architecture.

| Profile | Conceptual extension boundary | Must inherit | Must define separately | Current status |
|---|---|---|---|---|
| Runtime profile | Execution lifecycle, state, scheduling, observability, failure handling | Authority, evidence, reversibility, fail-safe, human-oversight invariants | Runtime components, APIs, storage, performance, deployment mechanics | Future |
| Provider profile | Model/provider capability and integration boundary | Provider neutrality, least authority, provenance, uncertainty, privacy/security boundaries | Provider contract, limitations, data handling, substitution, conformance evidence | Future |
| Physical-action profile | Boundary from digital decision to physical or external-world effect | Human agency, authorization, reversibility where possible, safety, evidence | Actuation authority, interlocks, safe states, verification, operational controls | Future |
| Enterprise profile | Organization, tenancy, identity, policy, audit, deployment, and support boundary | Constitutional and governance precedence, traceability, security/privacy | Enterprise roles, controls, retention, compliance, support, deployment | Future |

No future profile may weaken Foundations invariants or gain authority merely by being implemented. Each profile requires its own scope, requirements, evidence, conformance, and release treatment.

## 19. Candidate Architecture Invariants

These are candidate invariants derived from authoritative sources for validation during architecture synthesis. They are not new constitutional principles.

| Invariant | Source | Architectural consequence | Falsification test | Severity if violated |
|---|---|---|---|---|
| INV-01 Architecture remains subordinate to constitutional authority | SRC-001 §018; SRC-002 hierarchy | No architecture element may amend, override, or reinterpret Constitution outside authorized bounded process | Identify any architecture decision that changes constitutional meaning or precedence | Critical |
| INV-02 Every substantive architecture decision follows exactly one primary route | SRC-005; SRC-006; SRC-002 deterministic governance | No parallel primary approval or implicit authority | Classify representative cross-domain, migration, and lifecycle scenarios | Critical |
| INV-03 Evidence informs authority but does not become authority | SRC-001 §039; SRC-002 reviews/evidence | Claims and findings cannot self-approve architecture, conformance, or release | Search each transition for an evidence-only approval path | Critical |
| INV-04 No Draft or Review artifact is effective architecture | SRC-002 lifecycle | Discovery and synthesis remain provisional until accepted/released by valid authority | Attempt to use this artifact as an implementation or conformance baseline | Major |
| INV-05 Architecture identity is controlled by the Asset Register | SRC-007 | Architecture cannot self-allocate its governed identifier or registration state | Inspect identifier and registration source for final asset | Major |
| INV-06 Architecture boundaries are technology/provider-neutral | SRC-001 constraints; SRC-002 Purpose | No provider, model, language, runtime, or deployment choice becomes foundational without profile authority | Replace provider/deployment assumption and retest conceptual responsibilities | Major |
| INV-07 Human agency and consequential action authority remain explicit | SRC-001 principles and §035 | AI output cannot silently become human approval or action authority | Test observation, recommendation, approval, override, emergency, and physical-action scenarios | Critical |
| INV-08 Security and privacy boundaries are explicit before conformance/release | SRC-001 §§033–034; SRC-002 conformance | Unknown trust/data boundary blocks complete claim and release | Remove a security/privacy boundary and test whether conformance remains bounded | Critical |
| INV-09 Lifecycle transitions terminate and are evidenced | SRC-002 lifecycle/gates; SRC-005 | No silent transition, release, withdrawal, or deprecation | Enumerate every state transition and required authority/evidence | Major |
| INV-10 Future profiles extend rather than redefine Foundations | SRC-001 §037; SRC-004 | Runtime/provider/physical/enterprise work cannot silently change current invariants | Introduce profile capability and test precedence, authority, and traceability | Major |
| INV-11 Historical authority is immutable | SRC-001 bootstrap/review; SRC-002 change principles | Corrections use controlled revisions/addenda, not retrospective rewriting | Compare historical review, decision, and freeze records after correction | Critical |
| INV-12 Architecture claims remain bounded by declared scope and exclusions | SRC-004; SRC-002 conformance | No claim may exceed the architecture’s declared boundary | Test a runtime, provider, product, or physical-action claim against scope | Major |

## 20. Conflicts and Gaps

The following findings distinguish actual conflicts from missing evidence, incomplete downstream work, and status observations. No protected document is modified by this record.

| Finding | Severity | Source A | Source B | Conflict or gap | Consequence | Owner | WP-003 may continue? | Blocks synthesis? |
|---|---|---|---|---|---|---|---|---|
| CFG-001 Programme wording/status observation | Observation | SRC-008 WP-003 definition | Execution authorization and current status table | The exact phrase “READY FOR WP-003 IMPLEMENTATION” is absent and WP-003 remains Not Started while execution begins; the corrected definition nevertheless authorizes bounded discovery/synthesis preparation | Status traceability may lag execution evidence | Programme/TSC | Yes | No |
| CFG-002 Bootstrap/effectiveness gate | Major | SRC-001 bootstrap provisions | SRC-016 and SRC-008 | Constitutional bootstrap has not been executed; effective architecture authority and normative acceptance are therefore unavailable | Discovery and synthesis may be provisional, but no effective acceptance/release/ratification can occur | WP-009/WP-011/TSC | Yes, non-effectively | Yes for effective acceptance; no for synthesis |
| CFG-003 Terminology crosswalk incompleteness | Major | SRC-001 constitutional vocabulary | SRC-002 Framework vocabulary and historical review findings | The repository establishes vocabulary responsibilities but does not yet expose a complete cross-document terminology crosswalk | A term with different scope could alter architecture, authority, or conformance meaning | Framework/Asset Register/TSC | Yes for discovery | Potentially, if unresolved terms affect architecture semantics |
| CFG-004 Registration and architecture acceptance sequencing | Observation | SRC-007 registration lifecycle | SRC-008 WP-003 acceptance dependency | Provisional registration may support drafting, but accepted/released architecture requires controlled identity and metadata | Final architecture could be mistaken as authoritative if registration state is omitted | Records/Asset Register Custodian | Yes | No for discovery; yes for accepted asset |
| CFG-005 Effective Architecture Authority | Observation | SRC-005 M-11 | SRC-001 §018 and SRC-002 hierarchy | M-11 identifies the route, but no effective post-bootstrap delegation is evidenced in the current repository | Normative architecture acceptance cannot be claimed | Constitutional/TSC authority | Yes, non-effectively | No for synthesis; yes for acceptance |
| CFG-006 Historical review discrepancy | Observation | SRC-009 historical consolidation review | Current repository contents | An older review records earlier document absence/relationships that are no longer a complete description of the current repository | Historical record could be misread as current authority | Maintainers/Review readers | Yes | No; preserve record and date context |
| CFG-007 Release package absence of architecture asset | Minor | SRC-014 release surfaces | Current WP-003 execution state | v0.1.0 release package correctly remains NOT READY and does not contain a released Foundations architecture | No release claim is possible yet | Release Authority/WP-010 | Yes | No |
| CFG-008 Requirements baseline not yet present | Major | SRC-002 requirements/traceability | SRC-008 WP-004 | Architecture inputs can be discovered before requirements are baselined, but complete satisfies/constrains validation cannot yet be performed | Final architecture may need revision after WP-004 | WP-004 and Architecture Authority | Yes | No for discovery; yes for complete traceability |
| CFG-009 Evidence Model not yet present | Major | SRC-002 evidence/conformance/review | SRC-008 WP-008 | Architecture may identify evidence obligations, but it cannot define operational evidence ownership, structure, or production | Acceptance and conformance evidence cannot be completed yet | WP-008 | Yes | No for discovery; yes for evidence-complete acceptance |

No direct constitutional contradiction, hidden authority, parallel primary route, or circular approval path was discovered in the source set. The major items are explicit gates or unresolved inputs, not silently resolved conflicts.

## 21. Required Final Architecture Views

The final Foundations Reference Architecture should include the following views because each is authorized by WP-003 scope or required by source constraints.

| View | Required content | Primary source justification | Downstream use | Required maturity |
|---|---|---|---|---|
| V-01 System Context | Actors, external systems, AIOS boundary, purpose, assumptions | SRC-001 scope; SRC-004 | WP-004, WP-007 | Draft through independent review |
| V-02 System Boundary | Included responsibilities and explicit exclusions | SRC-004; SRC-002 scope | All downstream WPs | Draft through release |
| V-03 Conceptual Components | Candidate components/layers/responsibilities and ownership | SRC-001 contracts; SRC-003 layers | WP-004, WP-006 | Reviewable and traceable |
| V-04 Responsibility Model | Responsibility, authority, evidence, and failure owner per conceptual element | SRC-001 least authority; SRC-002 metadata | WP-004, WP-006, WP-009 | Reviewable |
| V-05 Interface Catalogue | Conceptual interfaces, information, trust, authority, and evidence semantics | SRC-001 §§020–023; SRC-004 | WP-004, WP-006, WP-007 | Reviewable |
| V-06 Dependency Graph | Authority, lifecycle, data, evidence, control, registration, conformance, release dependencies | SRC-002 traceability/gates; SRC-008 | WP-004–WP-011 | Reviewable |
| V-07 Authority Boundary | Constitution, TSC, Architecture, Conformance, Release, Review, Records, WP-009 boundaries | SRC-001 §018; SRC-005; SRC-006 | WP-006, WP-009, WP-011 | Must be explicit before acceptance |
| V-08 Trust Boundary | Human, AI, authority, evidence, external, provider crossings | SRC-001 §§033–035 | WP-007, WP-008 | Must be explicit before conformance |
| V-09 Data Boundary | Origin, responsibility, transformations, destination, provenance, visibility, sensitivity assumptions | SRC-001 privacy/evidence; SRC-002 | WP-007, WP-008 | Bounded; no storage schema |
| V-10 Evidence Boundary | Evidence origins, transformations, review, reliance, records, immutability | SRC-001 §039; SRC-002 | WP-006, WP-008, WP-009, WP-010 | Must identify obligations; model later |
| V-11 Human Oversight | Observation, review, approval, execution, override, consequential action | SRC-001 §035; SRC-004 | WP-007, WP-009, future profiles | Must be explicit |
| V-12 Security Boundary | Trust transitions and control objectives, not vendor controls | SRC-001 §033; SRC-004 | WP-007, WP-008 | Required for bounded claim |
| V-13 Privacy Boundary | Data/control transitions and ownership, not legal policy duplication | SRC-001 §034; SRC-004 | WP-007, WP-008 | Required for bounded claim |
| V-14 Lifecycle Boundary | Draft, review, acceptance, release, deprecation, archive, rejection, withdrawal, expiry where applicable | SRC-002 lifecycle; SRC-005 | WP-005, WP-009, WP-010 | Must be deterministic |
| V-15 Deployment Assumptions | Local/hosted/offline/online/interactive/batch/embedded constraints | SRC-001 constraints | Future profiles | Explicit assumptions only |
| V-16 Provider Neutrality | Provider/model/cloud substitution boundary | SRC-001 constraints; SRC-002 | Future provider profile | Explicit invariant |
| V-17 Future Profiles | Runtime, provider, physical-action, enterprise extension boundaries | SRC-001 §037; SRC-004 | WP-007 and future work | Conceptual only |
| V-18 Constraints and Assumptions | Constitutional, framework, governance, safety, security/privacy, deployment, and maturity limits | All authoritative sources | All downstream WPs | Must distinguish facts, assumptions, and questions |
| V-19 Architecture Invariants | Candidate invariants and falsification tests | Section 19 | WP-004, WP-007, WP-009 | Must be independently reviewable |
| V-20 Open Questions | Unresolved decisions with owner, impact, and resolution route | Section 23 | Programme and downstream WPs | Must not be hidden |

## 22. Downstream Consumption Matrix

| Architecture output | Consuming work package | Purpose | Maturity required | Blocking condition |
|---|---|---|---|---|
| Scope and exclusions | WP-004 Foundations Requirements Baseline | Bound requirements and prevent scope drift | Reviewable architecture draft; accepted before requirements acceptance | Missing boundary or scope conflict |
| Conceptual components and responsibilities | WP-004; WP-006 | Derive requirements and trace architecture responsibilities | Reviewable; accepted for baseline use | Unowned or overlapping responsibilities |
| Interface catalogue | WP-004; WP-006; WP-007 | Define constraints, traceability, and conformance subject matter | Reviewable; accepted for conformance | Undefined authority/trust/evidence semantics |
| Dependency graph | WP-004; WP-006; WP-009; WP-010 | Sequence requirements, evidence, exercise, and release gates | Reviewable; accepted for gate planning | Circular or hidden dependency |
| Authority boundary | WP-006; WP-009; WP-011 | Trace decisions, exercise governance, support ratification | Accepted and governed before normative reliance | Missing effective authority or route |
| Trust/data/privacy/security boundaries | WP-007; WP-008; WP-009 | Define conformance and evidence obligations and exercise cases | Accepted before conformance/release claim | Unknown trust or privacy boundary |
| Evidence boundary and obligations | WP-006; WP-008; WP-010; WP-011 | Assign provenance, evidence, review, and release relationships | Architecture accepted; operational model later | Evidence ownership or immutability undefined |
| Human oversight boundary | WP-004; WP-007; WP-009; future profiles | Derive requirements, conformance tests, and governance scenarios | Reviewable, accepted before claims | Consequential action authority ambiguous |
| Lifecycle boundary | WP-005; WP-006; WP-009; WP-010 | Register assets, trace transitions, exercise, and rehearse release | Deterministic and evidence-linked | Silent or fail-open transition |
| Deployment/provider neutrality | WP-007 and future profiles | Prevent vendor-specific claims from entering Foundations | Explicit assumptions; accepted before profile claims | Provider choice becomes foundational |
| Future profile boundaries | WP-004; WP-007; future implementation work | Preserve extension without redefining Foundations | Conceptual only in WP-003 | Profile expands current authority/scope |
| Candidate invariants and falsification tests | WP-004; WP-007; WP-009; WP-010 | Convert constraints to requirements, conformance, exercises, and gates | Independently reviewed | Unsupported or untestable invariant |

The maturity terms in this matrix are lifecycle gates, not new lifecycle states. “Reviewable” means suitable for review; “accepted” and “released” retain the Architecture Framework meanings and require their own authority and evidence.

## 23. Open Questions

| Question | Why material | Owner/route | Impact if unresolved | Current treatment |
|---|---|---|---|---|
| OQ-001 What authority will hold effective M-11 authority after constitutional transition? | Normative architecture acceptance depends on it | Constitutional/TSC authority under existing governance | Blocks accepted/effective architecture, not discovery | Record as a gate; do not create authority |
| OQ-002 When and how will the proposed architecture asset identifier be allocated? | The architecture cannot self-allocate identity | Records/Asset Register Custodian | Blocks controlled accepted/released asset metadata | Leave unallocated in discovery |
| OQ-003 Which constitutional/framework terms require a controlled crosswalk? | Vocabulary drift can change authority and conformance meaning | Framework/Asset Register/TSC route | May require a bounded clarification before acceptance | Identify terms during synthesis; do not create glossary |
| OQ-004 What is the correct conceptual component granularity? | Overly fine components create implementation leakage; overly coarse components hide responsibility | Architecture Authority/M-11 | Affects requirements and traceability | Keep candidates provisional |
| OQ-005 Which interfaces require explicit contract obligations? | Interface omission can cause hidden coupling or authority leakage | Architecture Authority and WP-004/WP-006 | Affects requirements, conformance, and evidence | Use interface catalogue and review |
| OQ-006 What data categories require sensitivity treatment? | Privacy/security boundaries depend on context and profile | Security/Privacy authority and WP-007/WP-008 | Affects bounded claims | Do not invent universal taxonomy |
| OQ-007 What evidence must be generated by which role at each transition? | Architecture can identify obligations but not operate the Evidence Model | WP-008, Records Custodian, applicable decision authority | Affects acceptance and release evidence | Record boundary only |
| OQ-008 Which human actions are mandatory for each consequential profile? | Action authority varies by use and risk | Requirements, security/privacy, future profiles, governance | Affects safety and conformance | Keep at conceptual boundary |
| OQ-009 Which future profiles are required for v1.0 scope? | Profiles can change dependency and evidence burden | Programme/TSC | Affects scope and release claims | Treat all listed profiles as future until authorized |
| OQ-010 What architecture changes are amendments, migrations, or ordinary lifecycle records? | Classification determines one primary governance route | Matrix/Inventory under GP-07 | Affects authority and review routing | Consume existing route; do not redefine |
| OQ-011 What minimum architecture evidence is required for WP-009 exercises? | Exercise completeness depends on stable scenarios and expected failures | WP-009 | Affects constitutional/readiness evidence | Supply candidates after synthesis |
| OQ-012 What evidence is sufficient for WP-010 release rehearsal? | Release must consume conformance and evidence without bypass | WP-010/M-16 | Affects release readiness | Record dependency only |
| OQ-013 What exact programme status transition records this discovery start? | Current table remains Not Started during execution | Programme/TSC | Status traceability lag | Observation CFG-001; no programme edit authorized |
| OQ-014 Are current architecture indexes sufficient for the unallocated discovery record? | Discoverability and registration must not be conflated | Records Custodian and maintainers | Affects contributor navigation, not architecture meaning | Use canonical architecture path and later register |

No open question is silently answered by this record. Each is either a downstream input, an authority-gated decision, or a bounded architecture-synthesis question.

## 24. Discovery Limitations

This discovery has the following limitations:

1. It is based on repository documents and metadata available at source revision 43b137ef261af87edc7d7e34e28acabbb6177e94.
2. No runtime, implementation, provider, deployment, API, storage, or operational system was inspected or assumed.
3. Bootstrap has not been executed. Constitutional transition, effective Architecture Authority, and normative acceptance are unavailable.
4. WP-004, WP-005, WP-006, WP-007, WP-008, WP-009, WP-010, and WP-011 have not been executed; their needs are represented only as programme dependencies and source-defined consumers.
5. The Governance Authority Inventory and Authority & Decision Matrix are non-effective review/baseline control assets as recorded by the repository; this artifact consumes their declared routing and does not make them effective.
6. Historical review records were read as evidence and were not rewritten or reconciled into a new narrative.
7. A complete cross-document terminology crosswalk does not yet exist. This record identifies that limitation without creating a glossary or changing definitions.
8. Asset registration for a final WP-003 architecture identifier is not performed here. The identifier remains unallocated.
9. No external legal, security, privacy, safety, operational, or provider evidence was independently obtained.
10. The programme status remains Not Started in its current table. The execution task begins discovery without authorizing a programme-document edit; this is recorded as CFG-001.
11. The corrected WP-003 programme definition in SRC-008 was consumed as an uncommitted working-tree correction present during drafting; it was not part of committed source baseline 43b137e. The future remediation commit will become the integrity anchor for the corrected provisional WP-003 inputs.

These limitations constrain the maturity and authority of all conclusions. They do not invalidate the discovery artifact as an input baseline.

## 25. Recommendation

**READY FOR ARCHITECTURE SYNTHESIS**

The repository contains sufficient bounded input to begin synthesis of a provisional Foundations Reference Architecture. The source set provides an explicit scope authorization, constitutional constraints, architecture method, governance routing, registration controls, lifecycle rules, review gates, known historical risks, and downstream consumers.

This recommendation is limited to synthesis. It does not authorize acceptance, release, conformance, ratification, constitutional transition, or any effective architecture authority. Synthesis must:

- remain a single bounded Foundations Reference Architecture;
- retain the exclusions in Section 6;
- preserve the invariants and open questions in Sections 19 and 23;
- use no self-allocated governed identifier;
- preserve the non-effective pre-bootstrap state;
- submit the resulting draft to the existing architecture and independent review routes;
- avoid creating a glossary, conformance specification, Evidence Model, or release procedure;
- resolve only discovery-phase errors unless an authorized review identifies a genuine protected-source contradiction.
