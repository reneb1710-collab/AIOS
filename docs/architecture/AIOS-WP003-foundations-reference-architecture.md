# AIOS WP-003 — Foundations Reference Architecture

**Work package:** WP-003 — Foundations Reference Architecture  
**Artifact type:** Provisional conceptual architecture  
**Architecture status:** Draft / provisional / non-effective  
**Revision:** Author Revision Batch 1 — self-review / internal challenge; not an independent review record; lifecycle acceptance not claimed  
**Review readiness:** Determined in Section 30; not a lifecycle state  
**Governed asset identifier:** Not allocated  
**Working decision identifiers:** ADR-WP003-001 onward; local synthesis register identifiers only, not allocated governed ADR assets  
**Target release:** AIOS v1.0 Foundations; not a release authorization  
**Source baseline:** 43b137ef261af87edc7d7e34e28acabbb6177e94 (governed source revision baseline; see Source-baseline provenance below)  
**Discovery input:** WP-003 Architecture Discovery and Input Baseline  
**Canonical location:** docs/architecture/  
**Authority:** Subordinate to the Constitution and Architecture Framework; bounded by the TSC authorization for WP-003  
**Effectiveness:** Pre-bootstrap; no effective Architecture Authority is assumed  

This document is one provisional Foundations Reference Architecture. It is not accepted, released, effective, conformance-bearing, or ratified.

**Source-baseline provenance:** The governed source revision baseline for this draft is commit 43b137ef261af87edc7d7e34e28acabbb6177e94 (43b137e). During drafting, the corrected WP-003 programme definition in AIOS-PROGRAM-0001 existed as an uncommitted working-tree input; it was not present in commit 43b137e, and the working-tree input therefore differs from the committed source baseline in this respect. Nothing in this document implies that the corrected programme definition existed in 43b137e. After this remediation is committed, the new commit becomes the integrity anchor for the corrected provisional WP-003 track.

## 1. Metadata and Status

### 1.1 Status boundary

This artifact is a Draft architecture record. It is suitable for technical architecture review and independent challenge if the readiness conditions in Section 30 are satisfied. It has no normative reliance authority before a valid later lifecycle decision.

The terms are deliberately separated:

- Draft is the current Architecture Framework lifecycle state.
- Review is a lifecycle state, not an approval.
- Review Ready is a readiness predicate, not a lifecycle state.
- Accepted is a later lifecycle state requiring an applicable authority, evidence, review disposition, and decision record.
- Released is a later lifecycle state for a declared scope.
- Effective is an authority and release condition, not a separate lifecycle state.
- Ratified is a constitutional/governance disposition and is not asserted here.

### 1.2 Identity boundary

The proposed identifier AIOS-ARC-CORE-000001 remains unallocated. This document does not allocate it, reserve it, or imply that it has been registered. Identity allocation remains the responsibility of the Records and Asset Register Custodian under the Engineering Asset Register.

The ADR-WP003 identifiers in Section 26 are local synthesis-register references. They are not separate ADR documents, do not create governed assets, and do not replace the repository’s ADR lifecycle.

### 1.3 Authority boundary

This architecture consumes:

- constitutional constraints from AIOS-0001 Constitution;
- architecture lifecycle and evidence rules from AIOS-0000A Architecture Framework;
- scope authorization from AIOS-TSC-0001;
- operational governance routing from the Authority & Decision Matrix and Governance Authority Inventory;
- identity and metadata rules from AIOS-0002 Engineering Asset Register;
- sequencing and downstream ownership from AIOS-PROGRAM-0001.

It does not create or modify any of those authorities.

## 2. Purpose

The purpose of this architecture is to define the smallest coherent conceptual Foundations boundary for AIOS.

It establishes:

- what Foundations is responsible for;
- what it explicitly excludes;
- which conceptual responsibilities must remain distinct;
- how authority, trust, data, evidence, human oversight, security, privacy, lifecycle, deployment, and future profiles relate;
- which interfaces and dependencies downstream work packages consume;
- which architecture invariants must survive technical review.

It does not define a runtime implementation. Its purpose is to make architecture reviewable, traceable, provider-neutral, and falsifiable before implementation-specific decisions are authorized.

## 3. Scope

### 3.1 Included scope

The Foundations Reference Architecture covers:

1. system context and boundary;
2. conceptual responsibilities and components;
3. module, agent, workflow, and interface contract boundaries;
4. conceptual interfaces and information relationships;
5. authority and trust boundaries;
6. data and evidence boundaries;
7. human oversight and consequential-action boundaries;
8. security and privacy boundaries;
9. lifecycle and dependency relationships;
10. deployment and provider-neutrality assumptions;
11. runtime, provider, physical-action, and enterprise extension boundaries;
12. architecture constraints, assumptions, invariants, risks, and open questions.

### 3.2 Explicit exclusions

The following remain outside WP-003:

| Exclusion | Architectural reason | Downstream owner |
|---|---|---|
| Requirements baseline | Requirements require their own source, ownership, verification, validation, and acceptance route | WP-004 |
| Evidence Model | Evidence obligations may be identified here, but operational evidence structures, production, retention, and custody belong downstream | WP-008 |
| Conformance specification or claim | Conformance requires a named profile and independent evidence against a bounded scope | WP-007 |
| Governance specification | Constitutional authority and operational routing already exist in governed assets | Constitution, Inventory, Matrix |
| Release procedure | Release state is a separate authority and lifecycle concern | WP-010 / M-16 |
| Asset registration | Identity and metadata are controlled by the Register Custodian | WP-005 / Asset Register |
| Runtime implementation | Runtime components, APIs, state, scheduling, and execution are implementation/profile concerns | Future runtime profile |
| Storage and database design | Storage technology and schemas would unnecessarily constrain provider and deployment neutrality | Future profile/implementation |
| Deployment topology | Infrastructure choices are not Foundations architecture | Future profile/implementation |
| Provider or model selection | Foundations must remain technology and provider neutral | Future provider profile |
| Product and UI design | Product presentation is not required to define the conceptual engineering boundary | Product/implementation work |
| Physical-action implementation | Physical effects require separate safety, authority, and evidence treatment | Future physical-action profile |
| Glossary | Vocabulary governance is not created by this architecture | Existing owners and approved clarification routes |

## 4. Architectural Principles

The architecture applies the following source-derived principles:

| Principle | Classification | Source | Architectural consequence |
|---|---|---|---|
| Constitutional subordination | Source-derived constraint | Constitution §018; Architecture Framework §16 | No architecture element can override constitutional authority |
| Evidence before lifecycle transition | Source-derived constraint | Constitution §039; Architecture Framework §§5, 11, 15 | Claims and transitions require identifiable evidence |
| Least authority | Source-derived constraint | Constitution core principles and §018 | Authority is scoped, explicit, and non-transferable by implication |
| Human agency | Source-derived constraint | Constitution core principles and §035 | AI output is not human approval or authority |
| Modularity and explicit contracts | Source-derived constraint | Constitution §§020–023 | Responsibilities and interfaces must be separable and reviewable |
| Observability and provenance | Source-derived constraint | Constitution evidence principles; Architecture Framework §§8, 13 | System-relevant claims and actions remain traceable |
| Reversibility and fail-safe behaviour | Source-derived constraint | Constitution core principles; §018 emergency provisions | Missing prerequisites fail closed; rollback and stop boundaries remain explicit |
| Privacy and security by design | Source-derived constraint | Constitution §§033–034 | Trust, data, security, and privacy boundaries are architecture concerns |
| Provider and deployment neutrality | Source-derived constraint | Constitution constraints; Architecture Framework purpose | No vendor, model, runtime, or deployment choice is foundational here |
| Deterministic lifecycle and governance | Source-derived constraint | Architecture Framework §§5, 15–16; Matrix/Inventory | State, authority, evidence, and decision paths must be inspectable |

The architecture adds no constitutional principle. Synthesis decisions are recorded separately in Section 26.

## 5. System Context

### 5.1 Context statement

AIOS Foundations is a conceptual engineering boundary around AI-assisted capabilities that may support human decision-making or authorized execution. The surrounding environment may include people, organizations, governance authorities, external systems, providers, future implementation profiles, and release/evidence processes.

The architecture does not assume that an AI capability is autonomous, reliable, authoritative, or safe merely because it produces an output. Authority comes from the applicable governed route. Evidence supports decisions but does not become authority.

### 5.2 Context actors and systems

| Context element | Role at the Foundations boundary | Trust/authority position | Output or relationship |
|---|---|---|---|
| Human or organization | Supplies intent, reviews information, makes authorized decisions, or performs authorized action | Human authority is context- and role-dependent; not inferred from system access | Intent, review, approval, execution, override, or action evidence |
| Constitutional and governance authorities | Define constraints, decision routes, authority, review, release, and ratification boundaries | Authoritative only within declared scope and lifecycle/effectiveness conditions | Constitutional, governance, review, release, and ratification records |
| AI-assisted capability | Produces analysis, recommendations, transformations, or bounded execution support | Limited capability; no implied governance authority | Outputs, uncertainty, provenance, and capability limitations |
| External system | Supplies or receives bounded information or action requests | External origin does not establish trust or authority | Data, responses, side effects, and evidence |
| Provider or model | Supplies a replaceable capability through a conceptual provider boundary | Provider/model choice is not architectural or constitutional authority | Capability outputs, limitations, and provider metadata |
| Requirements and evidence processes | Convert architecture into testable obligations and evidence | Downstream authorities remain independent | Requirements, evidence, validation, and findings |
| Conformance and release processes | Assess bounded conformance and release readiness | Independent authority boundaries | Conformance dispositions, release records, and readiness evidence |
| Future profiles | Specialize runtime, provider, physical-action, or enterprise concerns | May extend but not silently redefine Foundations | Profile-specific responsibilities, evidence, and conformance |

### 5.3 Context flow

Intent and constraints flow into architecture and requirements. Architecture defines boundaries and contracts. Implementations or profiles provide bounded capabilities. Outputs and evidence flow to humans, reviewers, conformance, release, and governance processes. Authority flows only through governed decision routes.

## 6. System Boundary

### 6.1 Inside the boundary

Inside the Foundations boundary are the conceptual responsibilities required to preserve:

- intent and invariants;
- explicit responsibility and contract separation;
- authority and decision boundaries;
- human oversight and consequential-action boundaries;
- trust, data, evidence, security, and privacy relationships;
- lifecycle and dependency semantics;
- provider/deployment neutrality;
- extension points for future profiles.

### 6.2 Outside the boundary

Outside are implementation products and operational mechanisms, including runtime services, APIs, databases, provider integrations, cloud infrastructure, user interfaces, product features, and physical actuators.

An external element may be connected to Foundations conceptually without becoming part of the Foundations architecture. Such an element must satisfy the applicable profile, requirements, evidence, conformance, and release boundaries before any claim is made about it.

### 6.3 Boundary test

An element belongs in Foundations only if removing its conceptual responsibility would make authority, trust, evidence, human action, lifecycle, or provider-neutrality semantics ambiguous. If it instead defines how software is built or deployed, it remains downstream.

## 7. Conceptual Architecture

### 7.1 Architecture shape

The architecture is organized as responsibility boundaries rather than physical services:

    Intent and Invariants
            |
            v
    Contract and Responsibility Boundaries
            |
            v
    Authority and Decision Boundaries
            |
            v
    Capability and Profile Boundaries
            |
            v
    Human Oversight and Consequential-Action Boundaries
            |
            v
    Evidence, Traceability, Conformance, and Release Interfaces

The arrows represent conceptual dependency and information flow. They do not prescribe process execution order, network topology, or software deployment.

### 7.2 Candidate treatment

| Discovery candidate | Treatment | Reason | Source | Architectural consequence | Downstream consumer |
|---|---|---|---|---|---|
| Intent and invariant boundary | Responsibility and boundary | It constrains every other responsibility but does not need a physical component | ARC-IN-001/002; Constitution; Charter | All elements inherit declared intent and invariants | WP-004, WP-006, WP-007 |
| Governance and authority boundary | Boundary and interface | Governance is an external authority relationship, not a Governance Service | ARC-IN-003/016/017; Constitution; Matrix; Inventory | Every substantive route remains externally governed and singular | WP-006, WP-009, WP-011 |
| Contract and responsibility boundary | Conceptual component | Distinct contract responsibilities are necessary to prevent hidden coupling | ARC-IN-005; Constitution §§020–023 | Modules, agents, workflows, and interfaces can be reasoned about separately | WP-004, WP-006, WP-007 |
| Requirements boundary | Downstream relationship | Requirements are required inputs but have a separate baseline and authority | ARC-IN-011/019; Framework; Programme | Architecture exposes constraints without owning requirements | WP-004 |
| Evidence and provenance boundary | Boundary and obligation | Evidence informs decisions but must not become a parallel authority | ARC-IN-008/011/024; Constitution §039; Framework | Provenance and reliance remain explicit without creating WP-008 | WP-006, WP-008, WP-009 |
| Risk and consequence boundary | Responsibility and boundary | Risk, consequence, and residual-risk relationships must remain visible without creating a risk-management system | ARC-IN-002/006; Constitution §§012–013; Matrix G-26/G-27 | Impact, reversibility, uncertainty, affected parties, risk evidence, and acceptance prerequisites remain explicit | WP-004, WP-007, WP-008, WP-009, WP-010, WP-011 |
| Conformance boundary | Downstream relationship and interface | Conformance is an independent bounded claim | ARC-IN-012; Framework; Matrix | Architecture supplies scope and obligations but cannot declare conformance | WP-007 |
| Release boundary | Downstream relationship and interface | Release is a separate authority and lifecycle transition | ARC-IN-012/019; Framework; Matrix | Release consumes architecture, conformance, and evidence without replacing them | WP-010 |
| Human oversight and consequential-action boundary | Responsibility and boundary | Human agency and action authority must remain explicit | ARC-IN-006; Constitution §035 | AI output cannot silently become approval or action authority | WP-004, WP-007, future profiles |
| Security and privacy boundary | Boundary and interface | Trust and data protection constraints cross all capabilities | ARC-IN-006; Constitution §§033–034 | Security/privacy concerns remain architecture-visible without inventing controls | WP-007, WP-008 |
| Operational and learning boundary | Future extension point | Operation and learning are necessary future relationships but not current runtime design | ARC-IN-007/014; Charter; Constitution §037 | Future operational evidence can inform controlled evolution | Future profiles, WP-008 |

### 7.3 Conceptual elements

The minimum conceptual elements are:

1. Intent and Invariants Boundary.
2. Contract and Responsibility Boundary.
3. Authority and Decision Boundary.
4. Capability and Profile Boundary.
5. Human Oversight and Consequential-Action Boundary.
6. Evidence and Traceability Boundary.
7. Risk and Consequence Boundary.
8. Conformance and Release Interface.

These are conceptual elements, not deployable modules.

## 8. Responsibility Model

Every conceptual element has a responsibility, authority boundary, input/output relationship, evidence obligation, and fail-closed treatment.

| Element | Responsibility | Authority | Inputs | Outputs | Dependencies | Trust assumptions | Evidence obligations | Failure behaviour | Owner/role | Lifecycle relationship |
|---|---|---|---|---|---|---|---|---|---|---|
| Intent and Invariants Boundary | Preserve declared purpose, constitutional constraints, and candidate architecture invariants | Constitutional authority is superior; no new authority created | Constitution, Charter, approved scope, evidence | Constraints, exclusions, invariant tests | WP-001; Architecture Framework | Source authority is valid and current within scope | Source clauses and rationale | Missing or conflicting source keeps architecture provisional | Authority not yet effective; provisional architectural treatment only | Constrains every lifecycle state |
| Contract and Responsibility Boundary | Separate module, agent, workflow, and interface responsibilities | M-11 governs substantive architecture decisions when effective | Constitutional contracts, architecture decisions, later requirements | Responsibility and contract descriptions | Constitution §§020–023; WP-004 | Components expose only declared responsibilities | Contract rationale, review, and traceability | Missing responsibility or contract prevents acceptance of affected scope | Architecture Authority after effective delegation; provisional treatment now | Draft/review/accepted/released contract versions |
| Authority and Decision Boundary | Represent decision routes, authority limits, review, appeal, and escalation relationships | Constitution, TSC, Matrix, and Inventory; no authority delegated by this architecture | Decision class, authority state, evidence, scope | Decision route and boundary reference | WP-001; WP-002 | Authority is current, scoped, and evidenced | Decision record, delegation, review, and appeal evidence | Missing/expired/conflicting authority fails closed | Constitutional/TSC/Architecture roles as applicable; no effective architecture authority assumed | Governs lifecycle transitions |
| Capability and Profile Boundary | Admit bounded AI, runtime, provider, and future profile capabilities | Capability has no governance authority by implication | Profile contract, capability output, limitations | Bounded capability output or action request | Future profiles; requirements; conformance | Provider and external inputs are limited until validated | Provenance, limitations, evaluation, and action evidence | Provider/runtime failure prevents reliance or action | Profile/implementation owner when authorized; provisional boundary now | Profile version and conformance lifecycle |
| Human Oversight and Consequential-Action Boundary | Distinguish observation, review, approval, execution, stop, override, and action | Applicable human, governance, security, safety, and release authority | Outputs, uncertainty, evidence, decision context | Review, decision, authorized action, stop, or rollback | Constitution §035; future profiles | Human role and authority are explicit | Human decision/action and outcome evidence | Rejection, absence, or uncertainty prevents consequential action | Assigned human/governance role; not invented here | Action and decision records follow applicable lifecycle |
| Evidence and Traceability Boundary | Preserve origin, transformation, review, reliance, and historical relationships | Evidence does not approve or amend | Source, review, exercise, implementation, evaluation records | Evidence references and trace links | WP-006; WP-008; Framework | Evidence provenance and integrity can be checked | Origin, reviewer, scope, limitations, custody, and immutability | Missing/invalid evidence prevents lifecycle transition | Records/evidence roles under WP-008 and applicable authority | Evidence accompanies every material transition |
| Risk and Consequence Boundary | Relate consequence, impact, reversibility, uncertainty, affected parties, risk evidence, residual risk, and acceptance prerequisites | Existing M-07/M-08 authorities only; this architecture creates no Risk Authority | Action context, hazards, affected parties, controls, uncertainty, evidence | Risk context, consequence assessment, residual-risk relationship, and required prerequisites | Constitution §§012–013; Matrix G-26/G-27; WP-007/WP-008 | Risk evidence is decision input, not authority | Hazard, control, residual-risk, owner, escalation, and review evidence are required downstream | Missing or invalid risk evidence blocks affected decision, conformance, or release | Risk Authority under effective delegation; authority not yet effective; provisional architectural treatment only | Risk state and reassessment accompany affected lifecycle transitions |
| Conformance and Release Interface | Expose bounded architecture inputs to conformance and release processes | M-15 and M-16 remain independent | Architecture scope, requirements, evidence, risks, conformance disposition | Conformance/release inputs and dependencies | WP-007; WP-010 | Consumers do not infer approval from architecture draft | Named profile, evidence, exception, release gate records | Missing conformance or release prerequisites prevents transition | Conformance and Release Authorities; not WP-003 | Accept/release gates consume architecture version |

Where no effective authority exists, the architectural treatment is provisional and cannot be used to approve or release the architecture.

### 8.1 Risk and consequence boundary

Risk is a property of a system in context, not a property of a model alone. The architecture therefore treats risk and consequence as a boundary crossing intent, capability, human oversight, evidence, conformance, and release.

The boundary must keep the following concepts distinct:

- consequence: the possible effect on people, systems, organizations, or the external world;
- impact: the magnitude or significance of that effect;
- reversibility: the ability to stop, undo, or remediate the effect;
- uncertainty: what is not known about the system, evidence, environment, or outcome;
- affected parties: people, organizations, systems, or other entities exposed to the consequence;
- risk evidence: evidence about hazards, controls, uncertainty, outcomes, and limitations;
- residual risk: risk remaining after controls and mitigations;
- risk acceptance: a governed decision, not an architecture conclusion;
- conformance: an independent bounded claim that consumes applicable risk evidence;
- release: a separate state decision that consumes current conformance and applicable risk dispositions.

Existing routes are consumed without alteration:

- G-26 → M-07 for bounded residual-risk acceptance;
- G-27 → M-08 for critical, constitutional, governance, security, privacy, safety, or reserved-risk acceptance.

M-07 and M-08 remain separate from M-15 conformance and M-16 release. Risk evidence may be required by those decisions, but risk evidence does not approve conformance or release. Operational risk thresholds, risk registers, and risk-management procedures remain downstream.

## 9. Contract Model

### 9.1 Contract categories

The Constitution identifies four conceptual contract categories. This architecture gives them a common boundary treatment without defining implementation syntax.

| Contract | Responsibility | Minimum conceptual obligations | Authority/evidence | Failure behaviour |
|---|---|---|---|---|
| Module contract | Define a distinct responsibility boundary | Purpose, inputs, outputs, authority limit, dependencies, failure behaviour, evidence obligations | Architecture decision and review evidence | Unclear ownership or forbidden coupling prevents acceptance |
| Agent contract | Define an AI-assisted capability boundary | Capability, limitations, uncertainty, input/output scope, human/authority boundary, provenance | Requirements, evaluation, security/privacy, and conformance evidence | Unsupported or over-broad capability cannot be relied upon |
| Workflow contract | Define an ordered or conditional engineering/operational relationship | Entry conditions, responsibilities, decision points, evidence, termination, rollback/stop conditions | Applicable governance route and lifecycle evidence | Missing evidence, authority, or termination fails closed |
| Interface contract | Define information, authority, trust, and evidence crossing between responsibilities | Purpose, information, provenance, authority implication, trust transition, failure behaviour | Architecture review and downstream requirements/evidence | Hidden coupling or ambiguous authority blocks acceptance |

### 9.2 Contract invariants

- A contract defines a boundary; it does not create authority.
- A provider or implementation cannot expand a contract’s authority.
- Evidence requirements are explicit but operational evidence structures remain downstream.
- Contract changes use the applicable Matrix route.
- Contract acceptance is not release.

## 10. Interface Catalogue

| Interface ID | Source | Destination | Purpose | Information exchanged | Authority implication | Trust implication | Evidence implication |
|---|---|---|---|---|---|---|---|
| IF-01 | Intent and invariants | Architecture | Constrain purpose and design | Intent, principles, exclusions, invariants | Architecture remains constitutionally subordinate | Source authority must be identified | Source clause and interpretation recorded |
| IF-02 | Governance route | Architecture decision | Classify and route substantive decisions | Decision class, authority, reviewers, evidence, appeal | Exactly one primary route | Authority state and scope must be valid | Decision and evidence records linked |
| IF-03 | Architecture | Requirements | Expose constraints and responsibilities | Scope, contracts, invariants, dependencies | Requirements do not approve architecture | Requirements are separate authoritative inputs | Derives-from, satisfies, constrains relationships |
| IF-04 | Architecture | Asset Register | Supply identity and metadata inputs | Title, owner, version, state, relationships | Registration does not approve content | Register Custodian controls identity | Registration record references architecture version |
| IF-05 | Architecture | Traceability | Establish architecture-side trace anchors | Sources, requirements, decisions, evidence, release | Trace records are not approvals | Origin remains inspectable | Bidirectional links required |
| IF-06 | Architecture | Conformance | Provide bounded architecture input | Scope, exclusions, invariants, contracts, limitations | Conformance remains M-15 | Claim scope cannot exceed architecture scope | Profile and verification evidence required |
| IF-07 | Architecture | Evidence | Identify evidence obligations | Origin, review, reliance, transition, custody | Evidence cannot approve | Evidence provenance and integrity matter | WP-008 owns model and operational production |
| IF-08 | Architecture | Governance exercise | Supply scenarios and expected routes | Decision cases, lifecycle transitions, failures | WP-009 executes but does not accept | Exercise evidence is independent | Findings and dispositions recorded |
| IF-09 | Architecture | Release rehearsal | Supply release dependencies | Accepted assets, conformance, evidence, risk | Release remains M-16 | Release cannot bypass conformance | Gate evidence and release record |
| IF-10 | Architecture | Ratification | Supply final baseline evidence | Reviewed architecture, registration, traceability, risk, conformance | TSC/constitutional route remains authoritative | Draft cannot self-ratify | Ratification evidence and effective date |
| IF-11 | Human | AIOS capability | Support observation, review, approval, execution, or stop | Output, uncertainty, provenance, decision context | Human authority is context-specific | AI output is limited | Human decision/action evidence where consequential |
| IF-12 | External/provider | AIOS boundary | Admit bounded data or capability | Input, output, provenance, limitation, capability metadata | External/provider does not gain authority | External origin is not trusted by default | Validation and reliance evidence required |

No interface defines a network protocol, API payload, storage schema, or provider integration.

## 11. Dependency Model

### 11.1 Dependency graph

    Constitution and bootstrap state
                    |
                    v
    Architecture Framework and lifecycle method
                    |
                    v
    Governance Authority Inventory and Decision Matrix
                    |
                    v
    WP-003 Foundations architecture
          |       |       |       |
          v       v       v       v
       WP-004  WP-006  WP-007  WP-008
          |       |       |       |
          +-------+-------+-------+
                    |
                    v
                 WP-009
                    |
                    v
                 WP-010
                    |
                    v
                 WP-011

WP-005 registration is a cross-cutting control dependency on identity and metadata. It may support provisional drafting, but an accepted or released architecture must be registered through the Asset Register lifecycle.

### 11.2 Dependency classes

| Dependency | Direction | Reason | Blocking condition | Timing |
|---|---|---|---|---|
| Constitutional | Constitution → architecture | Authority, principles, contracts, safety, privacy, review | Conflicting or unavailable constitutional source | All stages |
| Governance | Matrix/Inventory → architecture | Classification, primary route, review, evidence, appeal | No deterministic route or effective authority | All substantive decisions |
| Lifecycle | Framework → architecture | State, transition evidence, version, findings | Missing transition semantics | All lifecycle changes |
| Registration | Asset Register → architecture | Identity, metadata, ownership, relationships | Unallocated or unregistered final asset | Draft may be provisional; acceptance requires control |
| Requirements | Architecture → WP-004 | Constraints and responsibilities | Scope or contract ambiguity | Post-synthesis |
| Traceability | Architecture → WP-006 | Bidirectional evidence relationships | Orphan architecture claims | Post-synthesis |
| Conformance | Architecture → WP-007 | Bounded scope and obligations | No named profile or evidence | Acceptance/release |
| Evidence | Architecture → WP-008 | Evidence obligations and provenance boundaries | Unknown evidence owner | Acceptance/release |
| Exercise | Architecture → WP-009 | Governance scenarios and failure cases | Missing expected routes or failure behavior | Review/transition evidence |
| Release | Architecture → WP-010 | Release scope and gate ordering | Missing conformance/evidence/prerequisite | Release |
| Ratification | Architecture → WP-011 | Final baseline and constitutional route | Bootstrap or evidence incomplete | Ratification |

### 11.3 Cycle and leakage analysis

No circular dependency was found. Architecture defines obligations for requirements, evidence, conformance, and release, but does not absorb their ownership. Those downstream outputs return as evidence or decisions, not as authority to redefine architecture.

## 12. Authority Boundary

### 12.1 Authority map

| Authority or role | Permitted scope | Architecture relationship | Not permitted |
|---|---|---|---|
| Constitutional Authority | Constitutional meaning, reserved decisions, bootstrap, amendments, constitutional review | Superior source of constitutional constraints | Architecture amendment of Constitution by implication |
| Technical Steering Committee | Constitutional stewardship, reserved decisions, ratification, assigned release authority | Authorizes scope and later ratification | Architecture draft self-ratification |
| Architecture Authority / M-11 | Architecture boundary, interface, migration, architecture decision acceptance when effective | Required for substantive architecture acceptance | Constitutional amendment, reserved critical-risk acceptance, v1.0 ratification |
| Conformance Authority / M-15 | Bounded conformance disposition | Independent consumer of architecture and evidence | Architecture acceptance or release substitution |
| Release Authority / M-16 | Release state and release decision | Consumes accepted architecture and valid conformance/evidence | Conformance or constitutional substitution |
| Independent Review Authority | Independent findings and disposition | Challenges architecture and evidence | Approving architecture or creating authority |
| Architecture Review Authority | Technical architecture review | Reviews technical coherence and boundaries | Replacing the acceptance authority |
| Records / Asset Register Custodian | Identity, metadata, registration, record custody | Controls architecture identity and registration | Approving technical architecture by registration |
| WP-009 exercise owner | Governance exercise execution and operational evidence | Exercises expected routes and failure behavior | Accepting architecture or modifying governance |

### 12.1a Cross-domain authority coverage

The following authority coverage allows an independent reviewer to reconstruct representative cross-domain decisions. All authorities are existing roles or routes from the Constitution, Matrix, Inventory, or Framework. This table creates no authority.

| Authority | Source | Responsibility and decision scope | Relationship to WP-003 | Position |
|---|---|---|---|---|
| Constitutional Authority | Constitution §018; G-05/G-07/G-27/G-37 | Constitutional adoption, amendment, interpretation, reserved risk, and ratification | Supplies superior constraints; receives ratification evidence | Upstream |
| Technical Steering Committee | Constitution §018; TSC Resolution; M-01/M-08/M-17 | Exercises assigned Constitutional Authority and makes reserved constitutional decisions | Authorizes WP-003 scope and later receives ratification evidence | Upstream |
| Architecture Authority | Matrix M-11; Inventory G-41/G-49/G-50 | Architecture boundaries, interfaces, dependencies, migration, and substantive architecture approval | Intended acceptance authority after effective delegation; not effective here | Architectural |
| Requirements Authority | Matrix requirements route M-12; Inventory G-42 | Requirements baseline and requirement changes | Consumes architecture constraints; remains independent | Downstream/peer |
| Risk Authority | Matrix M-07; Inventory G-26 | Bounded residual-risk acceptance | Supplies or consumes risk decisions for affected architecture, conformance, and release | Downstream/peer |
| Security Authority | Matrix security route; Inventory G-28/G-55 | Security controls, exceptions, containment, disclosure, and remediation effects | Supplies security boundary and evidence inputs | Downstream/peer |
| Privacy Authority | Matrix privacy route; Inventory G-29 | Privacy controls, data use, retention, and privacy exceptions | Supplies privacy boundary and evidence inputs | Downstream/peer |
| Conformance Authority | Matrix M-15; Inventory G-30/G-31/G-32/G-33/G-56 | Bounded conformance claims, exceptions, suspension, revocation, and restoration | Consumes architecture scope and invariants; remains independent | Downstream |
| Release Authority | Matrix M-16; Inventory G-34/G-35/G-36/G-52 | Release inclusion, currentness, withdrawal, rollback, support, and waivers | Consumes accepted architecture, conformance, risk, and evidence | Downstream |
| Operations Authority | Matrix operational routes; Inventory G-55/G-59 | Operational continuity, recovery, support, and operational effects | Consumes architecture boundaries; may supply operational evidence | Downstream/operational |
| Domain Authority | Matrix M-14; Inventory G-44 | Domain standards, policies, specifications, and workflows | May consume or constrain architecture within domain scope | Downstream/peer |
| ADR Authority | Matrix M-13; Inventory G-43 | ADR approval, rejection, and release for consequential engineering decisions | Consumes architecture or records architecture-impacting decisions | Downstream/peer |
| Emergency Authority | Matrix M-06/GP-02; Inventory G-18/G-20 | Bounded emergency containment, suspension, rollback, withdrawal, and isolation | Architecture defines the boundary; emergency authority acts only within existing scope | Operational/external to WP-003 |
| Independent Review Authority | Constitution §039; Framework §11; Matrix review routes | Independent review findings and dispositions | Reviews architecture and evidence; cannot approve it | Review |
| Architecture Review Authority | Framework §11; Matrix architecture review route | Technical review of architecture coherence, interfaces, boundaries, and risks | Reviews WP-003 before any later acceptance route | Review |
| Records / Asset Register Custodian | Constitution §018; Framework §4; Asset Register; M-19 | Identity, metadata, registration, record custody, and index integrity | Registers and records architecture; does not approve technical content | Downstream/control |

The governing decision route remains the Matrix and Inventory route for the requested effect. A supporting authority in this table cannot become a second Primary Decision Authority.

### 12.2 Exactly-one-primary-route rule

Every substantive architecture decision must be classified through the Authority & Decision Matrix and Governance Authority Inventory. One and only one Primary Decision Authority is selected before approval. Supporting reviewers, consultees, evidence providers, records custodians, and appeal authorities do not become additional Primary Decision Authorities.

This architecture does not add decision classes or routing logic. Where a classification cannot be made, the decision remains unresolved and no transition occurs.

### 12.3 Authority availability

If authority is missing, expired, conflicting, or not effective:

- the architecture remains in its current lifecycle state;
- no lower role assumes the unavailable authority;
- no evidence record substitutes for the decision;
- no release or conformance claim proceeds;
- the issue is recorded and routed through the existing governance process.

### 12.4 Emergency authority boundary

Emergency behaviour is a bounded containment relationship, not a general authority to change constitutional or release state.

| Emergency concern | Existing route | Primary authority boundary | Permitted architectural effect | Prohibited effect |
|---|---|---|---|---|
| Emergency containment | G-18/G-20 → M-06/GP-02 | The single Emergency Authority named in the activation record, subject to the constitutional and Matrix limits | Temporary containment, rollback, withdrawal, suspension, isolation, or other supported reversible containment action | Cannot renew itself, approve release, declare conformance, amend the Constitution, or create durable release state |
| Emergency renewal | G-19 → Constitutional Authority exercised by the TSC | TSC constitutional route | Renew or extend only through the separate constitutional decision | Emergency Authority cannot renew itself; no implicit extension |
| Automatic expiry | Constitution §018.846 and recorded expiry condition | Constitutional expiry condition | Emergency authority expires automatically when valid renewal is absent | No authority may extend expiry by omission or operational convenience |
| Durable release-state transition | G-34/G-35/G-36/G-52 → M-16 | Release Authority | Release inclusion, withdrawal, rollback, support, or waiver as a separate release decision | Emergency containment cannot approve or permanently withdraw a release |
| Conformance | G-30/G-31/G-32/G-33 → M-15 | Conformance Authority | Conformance claim, exception, suspension, revocation, or restoration as separately governed | Emergency authority cannot declare or restore conformance |

Emergency containment evidence includes the trigger, threat scope, activating authority, permitted action, notifications, review, expiry, terminal condition, and release impact. Rollback, withdrawal, suspension, and isolation remain containment actions when used within the bounded emergency route; any durable release effect is separately classified as M-16.

## 13. Trust Boundary

| Boundary | Trusted relationship | Limited or untrusted element | Trust transition | Architectural control | Evidence implication | Authority implication |
|---|---|---|---|---|---|---|
| Human → AIOS | Human supplies intent, review, decision, or authorized action | System output may be uncertain or incomplete | Human intent becomes bounded system input | Preserve purpose, scope, uncertainty, and reviewability | Intent and consequential decisions remain traceable | Human authority is role- and context-dependent |
| AIOS → human | AIOS presents outputs, evidence, limitations, and uncertainty | Output is not approval or truth by itself | Automated result becomes human review input | Make provenance, uncertainty, and limitations visible | Review and decision evidence required | AI cannot grant human approval |
| Authority → system | Valid authority constrains a bounded action | Unrecorded, expired, or conflicting authority | Decision record becomes an applicable constraint | Verify scope, state, delegation, and evidence | Authority and decision record required | No authority is inferred from access |
| Evidence → decision | Evidence informs a governed decision | Evidence may be incomplete, invalid, or biased | Evidence is reviewed for reliance | Separate evidence from authority | Origin, transformation, reviewer, limitation | Evidence cannot approve or amend |
| External system → AIOS | External system supplies bounded information or capability | External origin does not establish trust | External input enters a validated boundary | Validate provenance, scope, integrity, and limitation | Input and reliance evidence required | External system gains no governance authority |
| Provider → AIOS | Provider supplies replaceable capability | Provider/model choice may fail or be unsuitable | Provider output enters profile boundary | Keep provider replaceable and bounded | Capability, limitation, and evaluation evidence | Provider cannot approve or release |

## 14. Data Boundary

This architecture defines conceptual data responsibility only. It does not define tables, schemas, storage, message formats, retention periods, or vendor data services.

| Data class | Origin | Responsibility | Transformation | Destination | Provenance/visibility | Sensitivity assumption |
|---|---|---|---|---|---|---|
| Intent and constraints | Human, organization, Constitution, Charter | Preserve meaning and declared scope | Interpretation into architectural constraints and requirements | Architecture, requirements, governance | Origin and interpretation visible to authorized reviewers | Context-dependent |
| AI/system output | Capability or implementation profile | Expose uncertainty, limitations, and provenance | Generation, evaluation, aggregation, presentation | Human, workflow, evidence | Output origin and limitations retained | May be sensitive depending on use |
| Decision record | Governed decision route | Preserve authority, evidence, rationale, scope, date, and state | Classification, review, decision, appeal, registration | Register, traceability, release/evidence | Authorized consumers require traceable visibility | Governed record treatment applies |
| Evidence record | Source, reviewer, exercise, implementation, evaluation | Preserve origin, integrity, reliance, and limitations | Collection, transformation, review, disposition | Decision, conformance, release, ratification | Controlled access and historical treatment | Defined by downstream evidence/privacy work |
| External/provider data | External system or provider | Bound use and validate reliance | Ingestion, validation, normalization, inference | Capability, human, evidence | Origin and trust status remain visible | Profile-specific |

Data ownership does not imply consequential-use authority. A data or provider owner cannot approve release, conformance, or constitutional state solely by supplying information.

## 15. Evidence Boundary

### 15.1 Evidence obligations

WP-003 identifies what evidence is needed; WP-008 will define the operational model.

| Transition or claim | Evidence required | Expected producer | Reviewer | Permitted reliance | Authority not created |
|---|---|---|---|---|---|
| Source-derived architecture constraint | Source identity, section, scope, and interpretation | Architecture authoring role | Architecture Review/Independent Review | Supports architecture reasoning | Does not approve architecture |
| Synthesis decision | Decision ID, source inputs, alternatives, reasoning, consequence | WP-003 authoring role | Architecture Review | Supports review and later route | Does not create authority |
| Architecture review | Scope, version, method, evidence, conflicts, findings, disposition | Architecture Review Authority and Independent Review Authority | Independent review route | Supports lifecycle decision | Reviewers do not approve |
| Lifecycle transition | Previous/new state, authority, date, evidence, findings, reason, version | Applicable records and decision roles | Applicable review/authority | Supports state transition | Evidence is not the transition authority |
| Registration | Identifier, metadata, owner, lifecycle, dependencies, relationships | Register Custodian | Applicable registration review | Supports controlled identity | Registration does not approve content |
| Conformance | Named profile, scope, requirements, verification, validation, security/privacy/risk evidence | WP-007 | Conformance Authority / independent review | Supports bounded conformance claim | Does not release or amend architecture |
| Release | Accepted assets, valid conformance, evidence, risks, release decision | WP-010 / Release process | Release Authority | Supports release state | Does not create conformance or constitutional authority |
| Ratification | Complete reviewed baseline, transition evidence, traceability, release evidence | WP-011/TSC route | Constitutional/TSC route | Supports ratification decision | No pre-bootstrap self-ratification |

### 15.2 Evidence fail-closed rule

If required evidence is absent, invalid, contradictory, out of scope, or not attributable, the applicable transition does not occur. No reviewer, records custodian, implementation owner, or downstream work package may silently waive the requirement.

## 16. Human Oversight

| Scenario | Human role | Automated role | Authority boundary | Evidence requirement | Expected failure behavior |
|---|---|---|---|---|---|
| Recommendation | Observe and evaluate a recommendation | Generate bounded recommendation with uncertainty | Recommendation is not approval | Output provenance, uncertainty, review context | Uncertainty or missing provenance prevents reliance |
| Decision support | Review evidence and alternatives | Compare, summarize, or calculate | Human decision authority remains explicit | Review and decision record | Human rejection stops the decision |
| Approval | Exercise assigned authority | Prepare evidence only | Only the routed Primary Decision Authority approves | Authority, evidence, rationale, date, scope | Unavailable authority leaves state unchanged |
| Automated execution | Execute only an already authorized action within a profile | Perform bounded execution | Automation cannot expand authority or scope | Action authorization, input, result, rollback evidence | Failure stops or rolls back according to profile |
| Emergency stop | Human or authorized mechanism stops unsafe activity | Detect or initiate bounded containment if authorized | Emergency containment cannot renew itself or change durable release state | Trigger, scope, action, expiry, result | Stop remains bounded and fail-closed |
| Rollback | Human/authorized role confirms or executes rollback | Restore a permitted prior state | Rollback cannot silently approve a new state | Authorization, target state, result, evidence | Invalid target or authority prevents rollback |
| Physical action | Assigned human or future profile performs consequential action | Assist or execute only under explicit profile authority | Physical authority is never inferred from digital output | Action authorization, safety evidence, outcome | No action if authority, safety, or evidence is incomplete |
| External-world consequence | Human/governance role authorizes consequence | System sends bounded request | External effect requires its own authority boundary | Request, recipient, response, outcome | Unavailable external system prevents completion |

### 16.1 Action-classification dimensions

The Constitution requires actions to be classified by impact, reversibility, uncertainty, and affected parties. This architecture defines those dimensions as conceptual inputs to oversight and authority selection. It does not create operational risk tiers or thresholds.

| Dimension | Architectural meaning | Oversight consequence |
|---|---|---|
| Impact | Potential magnitude and significance of the consequence | Greater potential impact requires stronger evidence, review, authority, and human control under the applicable profile or governance route |
| Reversibility | Ability to stop, undo, or remediate the consequence | Low reversibility requires stronger pre-action approval, interruption, rollback, and post-action inspection |
| Uncertainty | Unknowns in evidence, capability, environment, assumptions, or outcome | Greater uncertainty requires additional evidence, review, monitoring, or refusal to proceed |
| Affected parties | People, organizations, systems, or external entities exposed to the consequence | Broader or more vulnerable exposure requires stronger authorization, review, communication, and applicable consent or protection controls |

These dimensions do not themselves select an authority. They provide decision context for the existing Matrix route and downstream requirements, conformance, risk, security, privacy, and evidence work.

### 16.2 Oversight and action distinctions

| Activity | Conceptual distinction | Authority and evidence boundary |
|---|---|---|
| Observation | A person or system sees information, output, state, or evidence | Observation is not review, approval, authority, conformance, release, or consent |
| Recommendation | AIOS proposes an option, interpretation, or action | AI output ≠ approval; AI output ≠ authority; AI output ≠ conformance; AI output ≠ release; AI output ≠ consent |
| Decision support | AIOS organizes evidence, alternatives, assumptions, uncertainty, or consequences | The authorized decision-maker remains responsible for the decision record and evidence |
| Decision | An authorized actor selects an option or determines a governed state | Decision authority is selected through the existing route; evidence and alternatives remain recorded |
| Approval | A Primary Decision Authority authorizes a bounded proposal or transition | Reviewers, consultees, evidence providers, and records custodians do not become co-primary approvers |
| Automated decision | A system selects an outcome without a contemporaneous human selection | Permitted only where an applicable authority, risk context, profile, and requirements explicitly allow it; automation cannot create authority |
| Execution | A system or person performs an already authorized decision | Execution cannot expand scope, authority, or consequence beyond the decision record |
| Automated execution | A system performs an authorized action automatically | Requires valid prior authority, bounded inputs, safe-state behaviour, evidence, and an available stop or rollback path where applicable |
| Emergency stop | A bounded containment or interruption action | Routes through M-06/GP-02 where applicable; it cannot renew emergency authority or create durable release state |
| Rollback | Restoration of an authorized prior state or bounded containment state | Rollback cannot silently approve a new state or replace M-15/M-16 decisions |
| Physical action | A consequence affecting the physical world | Requires a future Physical Action profile, explicit authority, safety evidence, and applicable human control |
| External-world consequence | A consequence affecting an external person, organization, or system | Requires explicit authority, scope, evidence, and outcome handling; external transmission is not authorization |
| Post-action inspection | Review of what occurred, whether the result matched expectations, and whether remediation is needed | Inspection does not retroactively approve an unauthorized action; findings enter the applicable review, risk, conformance, release, or governance route |
| Appeal | A challenge to a substantive decision where the governing route provides an appeal | Appeal authority is separate from the original decision authority and cannot substitute for conformance, constitutional authority, or release authority |

The architecture therefore distinguishes an automated decision from automated execution: selecting an outcome and carrying out an authorized outcome are separate responsibilities and may require separate evidence and controls.

## 17. Security Boundary

| Boundary | Control objective | Authority dependency | Evidence obligation | Downstream owner |
|---|---|---|---|---|
| External input | Validate origin, scope, integrity, and limitations before reliance | Architecture/security/privacy route | Input provenance and validation | WP-007/WP-008 |
| Provider capability | Maintain provider neutrality, least authority, observability, and limitation visibility | Architecture and profile authority | Capability and evaluation evidence | WP-007/future provider profile |
| AI output | Prevent automated output from becoming unreviewed authority or action | Human/governance authority | Provenance, uncertainty, review | WP-007/WP-008/future profiles |
| Evidence used in governance | Verify provenance, scope, completeness, and reliance | Matrix-selected authority | Evidence chain and reviewer | WP-006/WP-008/WP-009 |
| Architecture entering release | Prevent release without architecture, conformance, and evidence prerequisites | M-11, M-15, M-16 | Gate records and release evidence | WP-010 |

No encryption, identity provider, network, cloud, authentication, or vendor-specific security mechanism is selected.

## 18. Privacy Boundary

| Boundary | Privacy objective | Authority dependency | Evidence obligation | Downstream owner |
|---|---|---|---|---|
| Human/user data → capability | Preserve purpose, minimization, provenance, and visibility | Security/privacy authority | Data origin, purpose, processing boundary | WP-007/WP-008 |
| Provider processing | Expose provider and deployment boundary without selecting one | Profile and privacy review | Processing limitation and reliance evidence | WP-007/future provider profile |
| Record → human/organization | Balance traceability with authorized visibility | Records/privacy authority | Access, review, and disclosure evidence where required | WP-008/enterprise profile |
| Evidence → release/ratification | Preserve auditability without treating unrestricted disclosure as a prerequisite | Release, records, privacy/security authorities | Integrity, scope, and controlled reliance | WP-008/WP-010/WP-011 |

No universal retention period, consent model, legal classification, or compliance policy is created.

## 19. Lifecycle Boundary

### 19.1 Canonical lifecycle

The architecture uses the Architecture Framework lifecycle:

Draft → Review → Revision → Accepted → Released → Deprecated → Archived

Rejected and Withdrawn are terminal outcomes where the Framework and applicable governance route provide them.

Review Ready is a readiness predicate. Effective is not a lifecycle state. Acceptance is not release.

### 19.2 Transition control

| Transition | Trigger | Governing class and route | Existing authority | Evidence expectation | Resulting state | Failure behaviour |
|---|---|---|---|---|---|---|
| Draft → Review | Draft is complete and submitted for technical review | G-38 → GP-07 → M-18 for the substantive lifecycle transition; M-19 records resulting metadata only | Primary lifecycle authority selected by the existing M-18 delegation; Architecture Review Authority conducts review | Complete draft, scope, source traceability, version, review package | Review | Remains Draft if scope, metadata, evidence, or authority is incomplete |
| Review → Revision | Review findings require correction or clarification | G-38 → GP-07 → M-18 | Primary lifecycle authority under M-18; reviewers provide findings, not parallel approval | Review record, findings, affected sections, revision reason | Revision | Remains Review until findings and revision scope are recorded |
| Revision → Accepted | Review disposition supports substantive architecture acceptance | G-41 → M-11 | Architecture Authority named in effective delegation | Independent review, complete evidence, valid authority, registered identity, decision record | Accepted | Remains Revision or Review if authority, evidence, registration, or disposition is absent |
| Accepted → Released | Accepted architecture is included in a declared release | G-48/G-52 → M-16 | Release Authority named in effective delegation | Accepted architecture, current M-15 conformance, applicable M-07/M-08 risk disposition, release package, rollback/withdrawal evidence | Released | Remains Accepted if release, conformance, risk, or evidence prerequisites fail |
| Released → Deprecated | Architecture is obsolete, unsafe, superseded, or no longer supported | G-39 → M-18 | Primary authority selected by the registered substantive class; Architecture Authority for substantive architecture deprecation | Deprecation rationale, impact, successor/migration, support and risk treatment | Deprecated | Remains Released if deprecation authority or evidence is missing |
| Deprecated → Archived | Deprecation conditions and historical retention requirements are satisfied | G-39 → M-18 | Primary authority selected by the registered substantive class; Records Custodian records the result through M-19 | Final state, retention/history record, successor or removal relationship | Archived | Remains Deprecated if retention, history, or authority conditions fail |
| Review/Revision → Rejected | Review or decision authority determines the architecture cannot proceed | G-41 or G-38 → GP-07 → M-11 or M-18 according to the requested effect | Architecture Authority for substantive rejection; lifecycle authority for lifecycle-only rejection | Review findings, rejection rationale, scope, record, traceability | Rejected; terminal for the rejected version | No normative reliance; remains in prior state until valid rejection is recorded |
| Released/other → Withdrawn | Valid withdrawal condition affects an architecture or release scope | G-39 → M-18 for architecture withdrawal; G-35/G-52 → M-16 when release state changes | Registered substantive authority or Release Authority for release withdrawal | Withdrawal reason, authority, affected scope, downstream impact, rollback/successor evidence | Withdrawn; terminal for the declared scope | No withdrawal if authority, evidence, or affected scope is undefined |

The route is now explicit without duplicating the Matrix. GP-07 selects one route by requested effect before approval; M-19 records metadata or the resulting decision but does not become a parallel substantive authority. Before bootstrap and effective delegation, the routes remain non-effective and fail closed.

### 19.3 Version and history

Every transition records previous state, new state, authority, date, evidence, findings, version, reason, and next review or expiry where applicable. Historical records are not rewritten; corrections use controlled revisions or addenda.

## 20. Deployment Assumptions

Foundations must remain conceptually valid across:

- local deployment;
- hosted deployment;
- offline operation;
- online operation;
- interactive workflows;
- batch workflows;
- embedded contexts;
- enterprise contexts.

These are compatibility assumptions, not deployment designs. A future profile must declare which assumptions it supports, which it restricts, what evidence is required, and what conformance scope it claims.

The architecture does not assume continuous connectivity, a particular execution environment, a specific storage layer, or a particular infrastructure operator.

## 21. Provider Neutrality

Provider neutrality is preserved by placing providers and models behind a bounded capability/profile interface.

| Choice | Foundations treatment |
|---|---|
| AI provider | Replaceable external/profile dependency; no authority by provider identity |
| Model family | Capability input; limitations and evaluation remain explicit |
| Cloud or local hosting | Deployment profile concern |
| Runtime | Future runtime profile/implementation concern |
| Database/storage | Future profile/implementation concern |
| Language/framework | Implementation concern |
| Vendor-specific safety mechanism | Profile/conformance/evidence concern |

The architecture remains valid if the provider, model, runtime, hosting, or storage implementation changes, provided the conceptual contracts, authority boundaries, evidence obligations, and invariants remain satisfied.

## 22. Future Profiles

### 22.1 Runtime profile

| Field | Definition |
|---|---|
| Extension boundary | Execution lifecycle, state, scheduling, observability, failure, rollback |
| Inherited invariants | Least authority, evidence, reversibility, fail-safe, human oversight, provider neutrality |
| New responsibilities | Runtime execution, state, scheduling, recovery, resource control |
| New authority requirements | Runtime operation, deployment, stop/rollback, and change authority |
| Additional evidence | Execution traces, state transitions, failures, rollback, operational review |
| Additional conformance | Runtime profile requirements and verification/validation |
| Additional release scope | Runtime implementation and supported deployment contexts |

### 22.2 Provider profile

| Field | Definition |
|---|---|
| Extension boundary | Model/provider capability and integration |
| Inherited invariants | Provider neutrality, provenance, uncertainty, least authority, privacy/security |
| New responsibilities | Capability mapping, limitation handling, substitution, provider data boundary |
| New authority requirements | Provider approval, data-processing, change, and conformance authority |
| Additional evidence | Capability evaluation, limitations, data handling, safety, substitution |
| Additional conformance | Provider profile and named capability claims |
| Additional release scope | Supported providers/models and declared limitations |

### 22.3 Physical-action profile

| Field | Definition |
|---|---|
| Extension boundary | Digital decision to physical or external-world effect |
| Inherited invariants | Human agency, safety, least authority, reversibility, evidence, fail-closed |
| New responsibilities | Actuation authority, interlocks, safe state, verification, outcome handling |
| New authority requirements | Physical-action, safety, emergency, and operational authority |
| Additional evidence | Authorization, safety checks, actuation, stop, rollback, outcome |
| Additional conformance | Physical-action safety and authority profile |
| Additional release scope | Specific physical capabilities and operating context |

### 22.4 Enterprise profile

| Field | Definition |
|---|---|
| Extension boundary | Organization, tenancy, identity, policy, audit, support, deployment |
| Inherited invariants | Constitutional precedence, traceability, security, privacy, least authority |
| New responsibilities | Enterprise roles, identity, tenancy, retention, compliance, support |
| New authority requirements | Organizational, tenant, compliance, support, and change authority |
| Additional evidence | Access, tenancy, policy, audit, support, and compliance evidence |
| Additional conformance | Enterprise profile and declared organizational scope |
| Additional release scope | Supported enterprise contexts and operational commitments |

Future profiles extend Foundations. They may not silently redefine its constitutional or architectural invariants.

### 22.5 Profile entry control

A future profile is not effective architecture merely because a profile document or implementation exists. Before a profile is relied upon for a declared scope, it must have:

1. controlled registration and identity under the Asset Register;
2. classification through the existing Governance Authority Inventory and Authority & Decision Matrix;
3. applicable requirements, review, and evidence;
4. an appropriate bounded conformance disposition where a conformance claim is made;
5. an applicable lifecycle, release, and effectiveness decision.

These are conceptual entry conditions. The downstream work packages and existing authorities define their procedures. No profile-specific authority is created here.

## 23. Constraints and Assumptions

### 23.1 Established constraints

- The Constitution remains the highest-level source of constitutional authority.
- The Architecture Framework controls artifact lifecycle, metadata, reviews, gates, and traceability.
- The Authority Matrix and Inventory control operational decision routing.
- The Asset Register controls identity and registration.
- AIOS v0.1.0 Foundations remains NOT READY.
- Bootstrap has not been executed.
- No effective Architecture Authority is evidenced.
- No conformance claim or release is created by this artifact.

### 23.2 Synthesis assumptions

| Assumption | Basis | Treatment if false |
|---|---|---|
| The TSC scope authorization remains valid for one bounded Foundations architecture | TSC Resolution | Stop the affected synthesis path and route the scope issue |
| The Matrix remains the operational routing control plane | Matrix/Inventory | Do not create a local route; record the conflict |
| Conceptual contracts can be expressed without implementation protocols | Constitution §§020–023; Framework | Split implementation detail into a downstream profile |
| Provider neutrality is a Foundations constraint | Constitution and Framework | Reassess scope through approved architecture governance |
| Requirements and Evidence Model work remain downstream | Programme and Framework | Do not absorb their ownership into WP-003 |

### 23.3 Unresolved assumptions

Effective M-11 delegation, asset identifier allocation, terminology normalization, detailed data sensitivity, evidence production, future profile scope, and consequential-action requirements remain open questions in Section 27.

## 24. Architecture Invariants

| Invariant | Architecture mechanism | Falsification scenario | Expected behaviour | Severity | Downstream evidence |
|---|---|---|---|---|---|
| INV-01 Architecture remains subordinate to constitutional authority | Intent/invariants and authority boundaries | Architecture decision changes constitutional meaning | Decision is rejected or remains unresolved; no architecture transition | Critical | Constitutional source, review, decision record |
| INV-02 Every substantive architecture decision has exactly one Primary Decision Authority | Matrix/Inventory interface and classification gate | Cross-domain or compound architecture change | One primary route selected; supporting authorities do not become primary | Critical | Classification and decision evidence |
| INV-03 Evidence informs but does not become authority | Evidence boundary separates evidence and decision | Evidence record is presented as approval | Evidence is reviewed; authority decision remains required | Critical | Evidence provenance and decision record |
| INV-04 Draft or Review material is not effective architecture | Lifecycle boundary and pre-bootstrap status | Implementation relies on this Draft | Reliance is prohibited; transition remains blocked | Major | Lifecycle and authority evidence |
| INV-05 Architecture identity is controlled by the Asset Register | Registration interface | Author self-allocates AIOS-ARC-CORE-000001 | Identifier remains unallocated; registration route required | Major | Register record |
| INV-06 Foundations remains provider/deployment neutral | Capability/profile boundary | Replace provider, model, cloud, or runtime | Conceptual architecture remains valid; profile changes separately | Major | Profile and conformance evidence |
| INV-07 Human agency and consequential action remain explicit | Human oversight and risk/consequence boundaries; action classification | AI recommendation is treated as approval, consent, authority, or action | Human/authorized decision remains necessary; action classification and evidence are required | Critical | Human, risk, action, and outcome evidence |
| INV-08 Security/privacy boundaries are explicit before conformance/release | Security/privacy and risk/consequence boundary views | Remove data/trust/risk boundary and attempt claim | Claim/release remains blocked | Critical | Security/privacy, risk, and conformance evidence |
| INV-09 Lifecycle transitions are deterministic and evidenced | Explicit G/M route table and lifecycle transition table | Missing authority/evidence or mismatched state | One existing route is selected by requested effect; otherwise state remains unchanged | Major | Classification and transition record |
| INV-10 Future profiles extend rather than redefine Foundations | Profile inheritance and entry-control conditions | Profile adds authority, bypasses conformance, or becomes relied upon without release | Profile is out of scope or requires separate registration, governance, evidence, conformance, and release | Major | Profile registration, conformance, and release evidence |
| INV-11 Historical authority is immutable | Version/history treatment | Rewrite historical review or decision | Correction uses controlled revision/addendum | Critical | Historical record and addendum evidence |
| INV-12 Architecture claims remain bounded by declared scope | Scope boundary and exclusions | Claim runtime/provider/product/physical capability here | Claim is rejected or deferred to profile | Major | Scope, requirements, conformance evidence |

## 25. Failure and Fail-Closed Behaviour

The following tests apply across the authority, trust, data, evidence, human, security/privacy, capability, and lifecycle boundaries.

| Failure condition | Boundary affected | Required behaviour | Resulting state/evidence |
|---|---|---|---|
| Missing authority | Authority/lifecycle | Do not approve, release, ratify, or infer delegation | State unchanged; missing authority recorded |
| Expired authority | Authority/lifecycle | Do not rely on expired authority | State unchanged; expiry evidence recorded |
| Conflicting authority | Authority/trust | Do not choose by convenience or repository location | Conflict recorded; route escalated through existing governance |
| Missing evidence | Evidence/lifecycle | Do not transition | State unchanged; evidence gap recorded |
| Invalid or out-of-scope evidence | Evidence/conformance | Exclude evidence from reliance until corrected/reviewed | Claim or transition blocked |
| Unavailable reviewer | Review/lifecycle | Do not treat unavailability as approval | Review remains incomplete |
| Unavailable external system | External/capability | Do not fabricate input or proceed with unknown state | Action or reliance stops; failure recorded |
| Provider failure | Capability/provider | Do not silently substitute an unvalidated capability | Capability fails or bounded fallback requires separate authority |
| Human rejection | Human oversight | Do not override a valid rejection through automation | Decision/action stops; rejection recorded |
| Rollback request | Human/action/lifecycle | Restore only an authorized valid prior state | Rollback evidence recorded; no new approval implied |
| Emergency stop | Human/action/emergency | Permit only bounded authorized containment; no self-renewal or durable release change | Containment/expiry evidence; normal governance remains separate |
| Lifecycle mismatch | Lifecycle | Do not skip Draft, Review, Acceptance, or Release prerequisites | State remains at valid prior state |
| Invalid registration | Registration/lifecycle | Do not treat an unregistered, mismatched, or self-allocated identity as an accepted or released architecture | Acceptance/release blocked; registration defect recorded |
| Release attempted before conformance | Conformance/release | Do not release, restore, or waive the current conformance prerequisite through architecture or emergency authority | State remains Accepted or prior valid state; M-15 evidence required |
| Scope violation | Scope/profile | Reject or defer outside-scope content | Scope finding and applicable downstream route |

Fail-closed means no authority, evidence, safety, or lifecycle prerequisite is silently waived. It does not mean that every operational failure requires total system shutdown; profile-specific safe-state behaviour must be defined by later authorized work.

## 26. Architecture Decision Register

The following decisions are synthesis decisions required to make the conceptual architecture coherent. They are not separate ADR assets.

| ADR ID | Decision | Classification | Source evidence | Reasoning | Alternatives considered | Consequence | Downstream impact | Open question |
|---|---|---|---|---|---|---|---|---|
| ADR-WP003-001 | Model Foundations as responsibility boundaries rather than deployable services | Architecture synthesis decision | ARC-IN-009/015; TSC Resolution scope; Architecture Framework Purpose | Prevents implementation leakage while preserving distinct responsibilities | Physical services; one monolith; unstructured document set | Components remain conceptual and contract-driven | WP-004/WP-006 receive responsibilities; implementation remains future | Granularity may be refined during review |
| ADR-WP003-002 | Treat intent and invariants as a boundary constraining all elements | Architecture synthesis decision | ARC-IN-001/002; Constitution §005 Constitutional Principles; §008 Evidence Standard; §013 Risk Framework | Every responsibility must preserve declared purpose and constitutional constraints | Treat intent as documentation only; embed constraints in each component | Cross-cutting constraints are explicit | Requirements, conformance, and review consume invariants | Terminology crosswalk remains open |
| ADR-WP003-003 | Keep governance external to architecture as an authority boundary | Architecture synthesis decision | ARC-IN-003/016/017; Constitution §018 Governance; Matrix M-01–M-19; Inventory G-41/G-49/G-50 | A Governance Service would create duplicate routing and hidden authority | Embed governance in architecture; create local route | Architecture consumes one primary route without redefining it | WP-006/WP-009 exercise route and authority | Effective Architecture Authority is not yet evidenced |
| ADR-WP003-004 | Use the constitutional contract categories as conceptual boundaries | Architecture synthesis decision | ARC-IN-005; Constitution §§020–023 | Existing contract vocabulary gives the smallest justified responsibility separation | Invent new component taxonomy; use implementation interfaces | Modules, agents, workflows, and interfaces remain distinguishable | WP-004 and WP-006 | Exact contract obligations require later requirements |
| ADR-WP003-005 | Keep evidence as a boundary and obligation, not a component or database | Architecture synthesis decision | ARC-IN-008/011; Constitution §039; Architecture Framework §§5, 8, 11, 15 | Evidence must support decisions without becoming authority; WP-008 owns the model | Evidence database; evidence service; no evidence boundary | Evidence origin/reliance is explicit without premature implementation | WP-006/WP-008/WP-009 | Evidence production and custody remain open |
| ADR-WP003-006 | Keep conformance and release as downstream interfaces | Architecture synthesis decision | ARC-IN-012; Architecture Framework §§10, 15; Matrix M-15/M-16 | Architecture must not declare its own conformance or release | Include conformance/release in architecture authority; duplicate gates | Independent separation of powers is preserved | WP-007/WP-010 | Profile scope and release evidence remain open |
| ADR-WP003-007 | Model human oversight and consequential action as an explicit boundary | Architecture synthesis decision | ARC-IN-006; Constitution §§012, 013, 035 | AI output cannot substitute for human authority or action approval; action dimensions determine oversight strength | Treat humans as external users only; automate by default | Observation, review, approval, execution, stop, action, inspection, and appeal remain distinct | WP-004/WP-007/future profiles | Profile-specific mandatory human actions remain open |
| ADR-WP003-008 | Keep security and privacy as architecture boundaries with control objectives only | Architecture synthesis decision | ARC-IN-006; Constitution §§033–034; Architecture Framework §§10, 12 | Security/privacy must be visible without inventing vendors or policies | Add security platform; defer entirely | Trust and data transitions are explicit; implementation remains downstream | WP-007/WP-008 | Sensitivity categories and controls remain open |
| ADR-WP003-009 | Place providers and runtimes behind future profiles | Architecture synthesis decision | ARC-IN-007/023; Constitution §§001, 037 and constraints; Architecture Framework Purpose | Provider/runtime choices must remain replaceable and neutral | Select provider/runtime now; omit boundary | Foundations survives implementation substitution | Future runtime/provider profiles | Required profiles for v1.0 remain open |
| ADR-WP003-010 | Apply the canonical Framework lifecycle without a WP-003 lifecycle | Source-derived constraint | ARC-IN-010; Architecture Framework §5 | A local lifecycle would create duplicate governance | Add Review Ready or Effective as states | Lifecycle semantics remain deterministic and shared | WP-005/WP-006/WP-009/WP-010 | Effective authority and registration sequencing remain open |
| ADR-WP003-011 | Require exactly one Primary Decision Authority for substantive architecture decisions | Source-derived constraint | ARC-IN-016/017; Matrix classification and single-primary route; Inventory G-41/G-49/G-50 | Prevents parallel approval, deadlock, and authority ambiguity | Multiple co-primary authorities; reviewer decides | Supporting roles remain separate from primary authority | WP-006/WP-009/WP-011 | Classification edge cases remain governed by Matrix |
| ADR-WP003-012 | Use fail-closed behaviour for missing authority, evidence, and lifecycle prerequisites | Architecture synthesis decision | ARC-IN-002/003/008/010; Constitution §§005, 008, 018, 039; Architecture Framework §§5, 11, 15 | Silent progression would undermine safety and governance | Fail-open; best-effort progression | State remains unchanged until prerequisites are satisfied | WP-007/WP-008/WP-009/WP-010 | Profile-specific safe-state details remain open |
| ADR-WP003-013 | Treat future profiles as extensions that inherit Foundations invariants | Architecture synthesis decision | ARC-IN-007; Constitution §037; TSC scope; Architecture Framework §§10, 15 | Prevents future implementation from silently redefining the baseline | Allow profiles to redefine core invariants | Profile authority, evidence, conformance, registration, and release remain separate | Future profile work and WP-007 | Profile priority remains open |
| ADR-WP003-014 | Keep architecture identity unallocated until Register Custodian action | Source-derived constraint | ARC-IN-018; Asset Register identity allocation and registration lifecycle | Self-allocation would create false registration and authority | Use proposed identifier now; allocate in architecture file | Draft remains traceable without claiming registration | WP-005 | Allocation timing remains open |
| ADR-WP003-015 | Preserve historical records and correct through controlled revisions/addenda | Source-derived constraint | ARC-IN-020/024; Constitution §018 historical integrity and §039 review; Architecture Framework §§5, 18 | Historical rewriting would corrupt authority and provenance | Rewrite historical records; maintain parallel narrative | History remains immutable and corrections traceable | WP-006/WP-008/WP-011 | Addendum process application remains open |
| ADR-WP003-016 | Treat release as consuming conformance and evidence, not architecture alone | Source-derived constraint | ARC-IN-012/019; Architecture Framework §§10, 15; Matrix M-15/M-16; Inventory G-30/G-34/G-52 | Release authority cannot bypass independent conformance | Architecture-only release; conformance-only release | Release gate preserves separation of powers | WP-007/WP-010 | Exact release package scope remains open |
| ADR-WP003-017 | Represent risk and consequence as an architectural boundary without creating risk governance | Architecture synthesis decision | ARC-IN-002/006; Constitution §§012–013; Matrix G-26/G-27 and M-07/M-08 | Risk dimensions must inform oversight, conformance, and release without becoming authority or a risk-management system | Omit risk from architecture; create a Risk Authority; create a risk model | Risk evidence and acceptance prerequisites remain visible and downstream-owned | WP-004/WP-007/WP-008/WP-009/WP-010/WP-011 | Operational thresholds and risk register remain open |
| ADR-WP003-018 | Represent action classification and human oversight as distinct conceptual activities | Architecture synthesis decision | ARC-IN-006; Constitution §§012, 013, 035; Matrix primary-route invariant | Prevents AI output, automated decision, or automated execution from becoming approval, authority, consent, conformance, or release | Treat all automation as one activity; create human-oversight policy | Impact, reversibility, uncertainty, affected parties, action, inspection, and appeal remain explicit | WP-004/WP-007/WP-008 and future profiles | Profile-specific action requirements remain open |

## 27. Open Questions

The fourteen discovery questions are retained. None is silently resolved.

| Question | Resolution status | Owner/route | Blocks Review Ready? | Blocks Acceptance? | Blocks Release? | Current treatment |
|---|---|---|---|---|---|---|
| OQ-001 Effective M-11 authority after constitutional transition | Unresolved | Constitutional/TSC route | No | Yes | Yes | Architecture remains provisional |
| OQ-002 Allocation of architecture identifier | Unresolved | Records/Asset Register Custodian | No | Yes | Yes | No identifier allocated |
| OQ-003 Controlled terminology crosswalk | Unresolved | Framework/Asset Register/TSC route | Potentially, if semantics conflict | Yes if meaning remains ambiguous | Yes | Terms used only within cited scope |
| OQ-004 Conceptual component granularity | Unresolved | M-11 architecture review route | No | Yes if responsibilities remain ambiguous | Yes | Minimum responsibility model used |
| OQ-005 Interface contract obligations | Unresolved | M-11 and WP-004/WP-006 | No | Yes for affected scope | Yes | Conceptual catalogue provided |
| OQ-006 Sensitive data categories | Unresolved | Security/Privacy and WP-007/WP-008 | No | Yes for affected claims | Yes | No universal taxonomy invented |
| OQ-007 Evidence ownership by transition | Unresolved | WP-008, Records Custodian, applicable authority | No | Yes | Yes | Obligations identified only |
| OQ-008 Mandatory human actions by profile | Unresolved | WP-004, WP-007, future profiles | No | Yes for consequential profiles | Yes | Boundary and scenarios defined |
| OQ-009 Future profile scope for v1.0 | Unresolved | Programme/TSC route | No | Yes for claimed profiles | Yes | Profiles remain future |
| OQ-010 Architecture change classification | Unresolved | Matrix/Inventory GP-07 | No | Yes for affected transition | Yes | Existing Matrix consumed; no local route |
| OQ-011 WP-009 exercise evidence | Unresolved | WP-009 | No | Yes for exercise-dependent readiness | Yes for ratification/release where required | Scenarios and expected failures provided |
| OQ-012 WP-010 release rehearsal evidence | Unresolved | WP-010/M-16 | No | No | Yes | Release dependencies defined |
| OQ-013 Programme status transition for discovery start | Unresolved | Programme/TSC | No | No | No direct architecture effect | Existing observation retained |
| OQ-014 Architecture index sufficiency | Unresolved | Records Custodian/maintainers | No | Registration/discoverability gate only | Yes for release packaging | Canonical path used; index update downstream |

## 28. Downstream Consumption

| Architecture output | Consumer | Purpose | Required maturity | Blocking condition |
|---|---|---|---|---|
| Scope and exclusions | WP-004 | Bound requirements and prevent scope drift | Reviewable architecture; accepted before requirements acceptance | Boundary contradiction |
| Components and responsibilities | WP-004/WP-006 | Derive requirements and trace ownership | Reviewable and traceable | Overlap or unowned responsibility |
| Contract model | WP-004/WP-006/WP-007 | Define constraints, traceability, and conformance subjects | Reviewable; accepted before conformance | Undefined contract authority |
| Interface catalogue | WP-004/WP-006/WP-007 | Define conceptual information, trust, authority, and evidence crossings | Reviewable; accepted for conformance | Hidden coupling or authority leakage |
| Dependency model | WP-004/WP-006/WP-009/WP-010 | Sequence downstream work and gates | Reviewable; accepted for gate use | Circular or hidden dependency |
| Authority boundary | WP-006/WP-009/WP-011 | Trace, exercise, and ratify governance relationships | Accepted and governed before normative reliance | Missing effective authority |
| Trust/data/security/privacy boundaries | WP-007/WP-008 | Define conformance and evidence obligations | Accepted before claims | Unknown boundary |
| Evidence boundary | WP-006/WP-008/WP-009/WP-010/WP-011 | Define provenance and transition obligations | Architecture accepted; model later | Evidence owner missing |
| Human oversight boundary | WP-004/WP-007/WP-009/future profiles | Derive requirements, tests, and scenarios | Reviewable and accepted before claims | Consequential-action ambiguity |
| Lifecycle boundary | WP-005/WP-006/WP-009/WP-010 | Register, trace, exercise, and rehearse transitions | Deterministic and evidenced | Silent transition |
| Deployment/provider neutrality | WP-007/future profiles | Prevent implementation choices becoming Foundations claims | Explicit assumptions | Provider coupling |
| Invariants and falsification tests | WP-004/WP-007/WP-009/WP-010 | Convert constraints into requirements, conformance, exercises, and gates | Independently reviewable | Unsupported invariant |

WP-003 does not absorb any downstream ownership.

## 29. Self-Falsification

| Challenge | Attack method | Result | Evidence | Failure if applicable | Corrective action |
|---|---|---|---|---|---|
| Authority leakage | Treat a conceptual element or reviewer as an approval authority | Passed | Sections 8 and 12; Matrix/Inventory | None | None |
| Circular dependency | Follow architecture → evidence → conformance → release → architecture | Passed | Section 11 staged graph | None; returned evidence is not authority | None |
| Provider coupling | Replace provider, model, cloud, or hosting assumptions | Passed | Sections 20–21; INV-06 | None | None |
| Runtime coupling | Interpret components as services, APIs, or databases | Passed | Sections 6–7; ADR-WP003-001 | None | None |
| Evidence-as-authority | Use evidence record as approval | Passed | Sections 15 and 25; INV-03 | None | None |
| AI-as-human-approval | Treat recommendation or output as human decision | Passed | Section 16; INV-07 | None | None |
| Governance-policy leakage | Add a local governance route or authority | Passed | Section 12; ADR-WP003-003/011 | None | None |
| Requirements leakage | Treat architecture constraints as the requirements baseline | Passed | Sections 3, 7, 28 | None | None |
| Conformance leakage | Treat architecture as a conformance claim | Passed | Sections 15, 17, 28 | None | None |
| Release-authority leakage | Treat architecture acceptance as release | Passed | Section 19; ADR-WP003-006/016 | None | None |
| Evidence-Model leakage | Define evidence schemas, storage, or retention | Passed | Section 15; ADR-WP003-005 | None | None |
| Identifier self-allocation | Assign AIOS-ARC-CORE-000001 in metadata or content | Passed | Section 1; ADR-WP003-014 | None | None |
| Future-profile expansion | Let a future profile redefine Foundations | Passed | Section 22; INV-10 | None | None |
| Historical-record mutation | Rewrite or replace historical review evidence | Passed | Section 23; ADR-WP003-015 | None | None |
| Fail-open behaviour | Remove authority/evidence/lifecycle prerequisite | Passed | Section 25; INV-09 | None | None |
| Consequential-action ambiguity | Permit automated physical or external action without authority | Passed | Section 16; INV-07 | None | None |
| Scope-boundary failure | Add runtime, product, provider, or physical implementation | Passed | Section 6; TSC scope | None | None |
| Lifecycle-state confusion | Treat Review Ready or Effective as lifecycle states | Passed | Section 1 and 19 | None | None |
| Downstream-WP absorption | Assign requirements, evidence, conformance, or release ownership to WP-003 | Passed | Sections 3 and 28 | None | None |
| Constitutional-precedence failure | Allow architecture to override constitutional meaning | Passed | Sections 4, 12, 24; INV-01 | None | None |
| Risk-and-consequence escalation | Treat impact, reversibility, uncertainty, or affected parties as an authority or risk threshold | Passed | Sections 8.1, 16.1, 24; G-26/G-27 | None | Risk dimensions inform existing routes but do not create authority or thresholds |

The architecture survives these challenges at the conceptual and pre-bootstrap level. The unresolved questions remain explicit and are not treated as failures that can be silently corrected within WP-003.

**Evidence classification of Section 29:** These challenges were executed by the architecture author during drafting as self-review / internal challenge (author-executed challenge). They are not independent review and do not constitute independent evidence. They do not substitute for the Architecture Review Authority or Independent Review Authority routes referenced in Sections 12 and 15; independent review of WP-003 remains outstanding.

## 30. Review Readiness

### 30.1 Readiness criteria

| Criterion | Result | Evidence |
|---|---|---|
| Required architecture views present | Pass | Sections 5–25 |
| Authority boundaries explicit | Pass | Section 12 |
| Risk and consequence boundary explicit | Pass | Sections 7, 8.1, 16.1, 17, 24 |
| Cross-domain authority coverage explicit | Pass | Section 12.1a |
| Trust, data, and evidence boundaries explicit | Pass | Sections 13–15 |
| Provider neutrality survives testing | Pass | Sections 20–21 and Section 29 |
| No implementation leakage | Pass | Sections 3, 6, 7, 21, 29 |
| Lifecycle semantics deterministic | Pass | Section 19 and INV-09 |
| All 12 invariants tested | Pass | Section 24 and Section 29 |
| All 20 self-falsification challenges executed | Pass | Section 29 |
| Unresolved questions explicitly recorded | Pass | Section 27 |
| No governed identifier self-allocated | Pass | Section 1 and ADR-WP003-014 |
| No downstream WP started | Pass | Section 28 and repository state |
| Draft/non-effective status preserved | Pass | Section 1 |
| Repository validation | Pass | Author-run repository validation: repository-wide link validation, git diff check, protected-file comparison, and structure checks completed after creation by the author; not independent verification |

### 30.2 Author Revision Batch 1 — author-resolved findings (not an independent review record)

The ARB findings below were raised and resolved by the author during the drafting self-review / internal-challenge pass. This section is an authoring-stage record, not a controlled independent review record: no independent reviewer participated, and no reviewer identity, date, findings, or disposition may be attributed to it. Each status means author-resolved / unverified by independent review. The independent review of WP-003 remains outstanding.

| Finding | Status | Architectural evidence |
|---|---|---|
| ARB-001 | Author-resolved / unverified by independent review | Risk and Consequence Boundary, Sections 7, 8.1, 17, 18, 24, and ADR-WP003-017; G-26 → M-07 and G-27 → M-08 are explicit |
| ARB-002 | Author-resolved / unverified by independent review | Action-classification dimensions and oversight distinctions in Section 16; ADR-WP003-018 |
| ARB-003 | Author-resolved / unverified by independent review | Complete cross-domain authority coverage in Section 12.1a using existing authorities only |
| ARB-004 | Author-resolved / unverified by independent review | Deterministic lifecycle trigger, route, authority, evidence, state, and failure table in Section 19.2 |
| ARB-005 | Author-resolved / unverified by independent review | Emergency containment, renewal, expiry, release, and conformance boundary in Section 12.4 |
| ARB-006 | Author-resolved / unverified by independent review | ADR register classifications are single-valued and distinguish source-derived constraints from synthesis decisions |
| ARB-007 | Author-resolved / unverified by independent review | ADR source citations use the most specific repository sections established during revision; remaining limitations are recorded as open questions |
| ARB-008 | Author-resolved / unverified by independent review | Future profile registration, classification, evidence, conformance, release, and effectiveness entry controls in Section 22.5 |
| ARB-009 | Author-resolved / unverified by independent review | Draft/provisional/non-effective status and revision activity are explicitly separated in Section 1; no lifecycle acceptance is claimed |

### 30.3 Readiness boundary

The architecture is suitable for Architecture Review. This does not mean it is Accepted, Released, Effective, or Ratified.

## 31. Limitations

1. Bootstrap has not been executed.
2. Effective M-11 Architecture Authority is not evidenced.
3. The architecture identifier remains unallocated.
4. WP-004 through WP-011 have not been executed.
5. No operational Evidence Model exists; only evidence obligations are defined.
6. No conformance profile or conformance claim exists.
7. No release procedure or release authorization exists.
8. No runtime, provider, storage, deployment, product, or physical-action implementation was inspected or designed.
9. The cross-document terminology crosswalk remains incomplete.
10. No external legal, security, privacy, safety, provider, or operational evidence was obtained.
11. Historical reviews remain immutable and were used as evidence only.
12. AIOS v0.1.0 Foundations remains NOT READY.
13. No controlled independent WP-003 review record is currently present; no reviewer identity, date, findings, or disposition may be attributed to this artifact; and the independent review remains outstanding.

These limitations block acceptance, release, and ratification where applicable. They do not block technical architecture review of this provisional synthesis.

## 32. Recommendation

**READY FOR ARCHITECTURE REVIEW**

This provisional Foundations Reference Architecture is coherent enough for technical architecture review and independent challenge.

The recommendation is limited to review entry. It does not authorize:

- acceptance;
- release;
- effectiveness;
- conformance;
- ratification;
- constitutional amendment;
- allocation of AIOS-ARC-CORE-000001;
- commencement of WP-004 through WP-011.

Any review finding that requires protected constitutional or governance changes must be returned through the existing authority route rather than corrected silently in this artifact.
