# AIOS-0000A - Architecture Framework Specification

Version: Draft 0.1  
Status: Draft for Architectural Review  
Document type: Architecture Framework Specification  
Scope: How AIOS is engineered, documented, reviewed, traced, tested, accepted, released, and evolved  
Authority: Subordinate to the ratified AIOS Constitution; provisional during draft review

## Normative vocabulary

MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT, and MAY are normative terms.

A document is a governed engineering artifact. An artifact is any versioned document, record, schema, test, evaluation, decision, or release evidence used to engineer AIOS. A baseline is an approved immutable set of compatible artifacts. A conformance claim is a bounded assertion against a named profile. A finding is a review observation with severity, owner, state, and disposition.

The framework is semantically independent of tools and file formats. Markdown may be used as the repository source format, but another toolchain may conform if it preserves identity, metadata, relationships, history, evidence, and meaning.

## 1. Purpose and authority

### Purpose

This specification defines the engineering framework used to create every future AIOS artifact. It does not define AIOS runtime behaviour, model selection, product features, or implementation.

### Responsibilities

The framework governs document taxonomy, lifecycle, versioning, work packages, requirements, traceability, ADRs, conformance, reviews, risk, testing, templates, gates, governance, repository structure, knowledge evolution, and change.

### Constraints

It MUST remain technology-, vendor-, model-, language-, and implementation-independent. It MUST support local, hosted, online, offline, individual, organisational, and distributed work.

### Design rationale

AIOS-0001 defines what AIOS must preserve. AIOS-0000A defines how those commitments become durable engineering artifacts.

### Success criteria

An independent team can create, review, trace, test, release, and retire an AIOS artifact without undocumented founder knowledge.

### Potential failure modes

The framework becomes bureaucracy, is mistaken for runtime architecture, or is bypassed through informal documents and untracked decisions.

### Future extensibility

New artifact types, reviews, schemas, repositories, and authorities may be added through section 22 if they preserve identity, traceability, evidence, review, and authority.

### Dependencies

AIOS-0001, governance charter, repository policy, and profiles defined here.

### Acceptance criteria

Acceptance requires constitutional authority or an approved interim delegate to ratify the authority relationship, taxonomy, lifecycle, conformance rules, and initial repository layout.

## 2. Framework principles

1. One stable identity per governed artifact; IDs are never reused.
2. Named authority for every decision, approval, release, and exception.
3. Traceability from requirements through architecture, decisions, tests, risks, and releases.
4. Evidence before lifecycle progression.
5. Separation of duties for high-risk work.
6. Explicit scope, exclusions, dependencies, and limitations.
7. Migration and rollback preferred; irreversible change receives stronger review.
8. No silent semantic change.
9. Risk-proportionate process.
10. Inspectable non-sensitive evidence.
11. Deterministic records, states, relationships, and gate decisions.
12. Human accountability remains with the designated owner or authority.
13. The smallest process that controls the risk is preferred.
14. Decisions, failures, and rationale become institutional knowledge.

The principles are not a complete conflict hierarchy; governance and risk rules resolve conflicts.

## 3. Artifact model and taxonomy

AIOS engineering is a directed graph:

Mission and principles -> requirements -> architecture -> decisions -> specifications -> implementation -> tests and evaluations -> risks and findings -> acceptance -> release -> operational evidence -> change or deprecation.

A plain hyperlink is not traceability unless its relationship type is recorded.

Artifacts SHALL distinguish constitutional invariants, framework rules, architecture, requirements, standards and policies, specifications, guidance, and evidence. A guide cannot override a standard. An implementation note cannot override a requirement. A release record cannot rewrite an accepted decision.

| Type | Prefix | Purpose | Owner |
|---|---|---|---|
| Constitution | CON | Highest principles and authority | Constitutional Authority |
| Architecture Framework | AF | Engineering process and artifact governance | Architecture Authority |
| Architecture | ARC | System structure, boundaries, qualities | Domain Architect |
| Requirement | REQ | Testable obligation or constraint | Requirements Owner |
| Architecture Decision Record | ADR | Significant durable decision | Decision Owner |
| Standard | STD | Reusable technical or process rule | Standard Owner |
| Policy | POL | Governance, safety, privacy, security, operations | Policy Owner |
| Specification | SPEC | Detailed contract or behaviour | Specification Owner |
| Workflow | WF | Ordered process with state and evidence | Workflow Owner |
| Evaluation | EVAL | Validation method and result | Evaluation Owner |
| Test | TEST | Verification method and result | Test Owner |
| Risk Assessment | RISK | Risk, controls, acceptance, monitoring | Risk Owner |
| Release | REL | Published compatible artifact set | Release Authority |
| Conformance Report | CONF | Bounded profile claim | Conformance Owner |
| Guide | GUIDE | Explanatory material | Guide Owner |
| Glossary | VOC | Controlled terminology | Vocabulary Owner |
| Change Proposal | CHG | Proposed change | Change Owner |
| Incident/Postmortem | INC | Failure, response, learning | Incident Owner |

Each artifact MUST have one primary type. Subtypes may be added but must retain parent lifecycle, identity, traceability, and authority rules.

## 4. Metadata, identifiers, and files

Every governed artifact MUST declare ID, title, type, version, status, owner, authority, scope, classification, created date, updated date, effective date, supersession, dependencies, references, traceability, risk profile, reviewers, approval, conformance profile, and change history.

Identifiers MUST be unique, stable, immutable after publication, never reused, human-readable, machine-parseable, and independent of file path.

Recommended prefixes are AIOS-0000A, ARC, REQ, ADR, STD, POL, SPEC, EWP, RISK, TEST, EVAL, REL, and CHG followed by domain and sequence. A filename is not an identity.

Canonical filenames should use:

id-lowercase-kebab-case-title.format

Repository source should use Markdown with structured metadata. Serialization can change if semantic fields are preserved.

## 5. Lifecycle

Required lifecycle:

Draft -> Review -> Revision -> Accepted -> Released -> Deprecated -> Archived

Rejected and Withdrawn are terminal states.

Draft has no normative reliance. Review is complete enough for declared review. Revision retains prior evidence while addressing findings. Accepted is approved for release preparation. Released is effective for declared scope. Deprecated has a replacement or retirement path. Archived is historical and non-authoritative. Rejected records why a proposal failed. Withdrawn records why an owner removed it.

Every transition MUST record prior state, new state, authority, date, evidence, open findings, version, reason, and next review or expiry.

No artifact may move directly from Draft to Released. Emergency containment may bypass sequencing only when time-bounded, marked emergency, retrospectively reviewed, and reconciled.

## 6. Versioning, baselines, and compatibility

Use MAJOR.MINOR.PATCH.

MAJOR changes meaning, authority, required fields, interfaces, lifecycle, or acceptance. MINOR adds compatible behaviour, clarification, or optional capability. PATCH is editorial or non-semantic.

A clarification is not a patch when independent teams could previously implement different behaviour.

Labels are Experimental, Draft, Accepted, Released, Baseline, LTS, Deprecated, and Archived. LTS is a support commitment, not a version.

A baseline MUST list artifact IDs and versions, exclusions, effective date, support window, limitations, residual risks, migrations, release authority, compatibility statement, and integrity record. Baselines are immutable; corrections create new versions.

Compatibility claims MUST state whether they cover syntax, data, semantics, authority, privacy, errors, performance, operations, governance, or migration. Stable file paths do not prove semantic compatibility.

## 7. Engineering Work Packages

An EWP is the smallest governed unit of work that produces a defined outcome.

Every EWP MUST define objective, problem, scope and exclusions, inputs, outputs, dependencies, constraints, risks, owner, approver, status, priority, assumptions or resources, review method, acceptance criteria, completion criteria, verification, validation, target release, change impact, and produced artifacts.

Lifecycle:

Proposed -> Approved -> In Progress -> Blocked or Review -> Accepted -> Complete

An EWP is ready only when objective, scope, owner, dependencies, acceptance, review, risk, and outputs are explicit. It is complete only when outputs, traceability, tests, risks, documentation, and approvals are complete.

## 8. Requirements and traceability

Every requirement MUST contain a stable ID, one normative statement, rationale, source, scope, priority, risk, dependencies, verification, validation, acceptance criterion, owner, status, and downstream links.

Classes are functional, quality, interface, data, security, privacy, safety, operational, governance, legal or regulatory, compatibility, and documentation.

Relationship types are derives-from, satisfies, depends-on, constrains, implements, verifies, validates, mitigates, accepted-by, supersedes, conflicts-with, informs, and released-in.

Every released requirement needs a source or rationale and verification or validation mapping. Every baseline artifact needs an upstream driver and downstream acceptance or operational use.

A baseline MUST contain a bidirectional matrix from source to requirement to architecture or decision to specification to implementation or workflow to test or evaluation to risk or finding to release. Orphans, dangling links, circular dependencies, and unresolved conflicts fail acceptance.

Requirement changes MUST identify affected artifacts, tests, risks, interfaces, releases, users, and migrations.

## 9. Architecture Decision Records

An ADR is required for a public or cross-module contract, dependency, security, privacy, safety, authority, governance, compatibility, standard, high residual risk, material alternative, or difficult-to-reverse decision.

Every ADR MUST contain ID, title, status, date, owner, authority, context, drivers, decision, alternatives, consequences, risks, controls, dependencies, affected requirements and artifacts, evidence, implementation and migration impact, review date, supersession links, and reversal or deprecation conditions.

ADR lifecycle:

Proposed -> Review -> Accepted or Rejected -> Released -> Superseded or Deprecated -> Archived

High-risk ADRs require an independent reviewer. The decision owner cannot be the sole approver.

## 10. AIOS Conformance

An artifact, work package, component, or release is AIOS Compliant only when it makes a bounded claim against a named profile and has profile evidence. A bare compliance label is invalid.

A claimant MUST identify Constitution and Framework versions, scope, exclusions, metadata, applicable MUST requirements, dependencies, contracts, verification, validation, security, privacy, risk, limitations, exceptions, approval, effective version, support window, and change history.

Initial profiles:

- AF-DOCUMENT-BASELINE: metadata, sections, lifecycle, traceability, review, versioning;
- AF-REQUIREMENT: atomicity, verification, validation, ownership, traceability;
- AF-ADR: decision, alternatives, consequences, authority, links;
- AF-MODULE: contract, dependencies, errors, risk, security, privacy, tests;
- AF-AGENT: identity, authority, capability scope, stop conditions, actions, oversight;
- AF-WORKFLOW: state, transitions, approvals, retry, compensation, recovery;
- AF-RELEASE: baseline integrity, compatibility, migration, risk, tests, authority;
- AF-LTS: operational evidence, support, incidents, review cadence; and
- AF-PHYSICAL-ACTION: interlocks, real-time, certification, physical safety, professional sign-off.

An exception MUST contain requirement, scope, reason, impact, control, owner, approver, expiry, review date, and closure plan. Expired exceptions fail conformance. Conformance may be suspended or revoked for stale evidence, open Critical findings, changed dependencies, invalid scope, or incidents.

## 11. Reviews

Reviewers assess evidence rather than author intent. Independence increases with risk.

| Review | Question | Required output |
|---|---|---|
| Architecture | Is structure, boundary, and quality sound? | Findings, score, disposition, links |
| Governance | Is authority and accountability valid? | Authority matrix and decision |
| Adversarial | How could it fail or be misused? | Scenarios and controls |
| Security | Are threats and controls adequate? | Threat model and residual risk |
| Quality | Is it complete, clear, consistent, maintainable? | Score and changes |
| Release | Is it ready to become effective? | Release decision and evidence |

Critical blocks acceptance or release. Major blocks release unless an authority accepts a time-bound exception. Minor is assigned and scheduled. Editorial has no material semantic impact. Observation records future improvement.

A review record MUST include scope, version, reviewers, conflicts, evidence, method, findings, scores, dissent, disposition, actions, owners, due dates, and re-review trigger.

Adversarial review MUST test ambiguity, authority, untrusted input, dependency failure, misuse, scale, privacy, security, rollback, future model replacement, and fork divergence.

## 12. Risk

Every non-trivial EWP and release MUST consider technical, operational, security, privacy, safety, data and knowledge, governance, legal or regulatory, financial, compatibility, maintainability, community, human, and physical risk where applicable.

Use five-point Severity, Likelihood, and Detectability scales. Record inherent and residual risk.

Every risk MUST have owner, controls, affected parties, assumptions, residual exposure, monitoring, expiry or review date, and approval. The owner cannot accept risk above assigned authority. Critical constitutional, safety, security, privacy, and governance risks require the highest applicable authority and independent review.

Released risks MUST define signals, thresholds, response, owner, review cadence, and escalation.

## 13. Testing and evaluation

Verification asks whether an artifact satisfies requirements. Validation asks whether the requirement, architecture, workflow, or product solves the intended problem. Acceptance is an authority decision; passing a test is not acceptance.

Changes MUST identify regression suites for semantics, interfaces, permissions, provenance, privacy, security, performance, migration, and documentation as applicable.

Conformance tests MUST include valid and invalid metadata, lifecycle transitions, traceability, contracts, evidence, exception expiry, reviews, and release claims. Architecture tests MUST check dependencies, layer boundaries, ownership, interfaces, data flow, controls, and forbidden coupling.

The framework requires deterministic identifiers, metadata, state transitions, traceability, gates, and decisions. Probabilistic AI outputs may vary, but must publish tolerances, calibration, distributions, or accepted variance.

A test result MUST include ID, version, environment, inputs, method, expected result, observed result, date, operator or system, artefacts, limitations, and disposition.

## 14. Templates and references

Every normative specification MUST contain metadata, purpose and scope, responsibilities, constraints, requirements, rationale, dependencies, relationships, risks and failure modes, verification and validation, acceptance criteria, future extensibility, cross references, open questions or an explicit none statement, change history, and approval.

Templates SHALL exist for architecture, requirement, ADR, standard, policy, specification, workflow, evaluation, test, risk, release, conformance, change proposal, and incident/postmortem.

References MUST identify source, version or date, access condition, relevance, and whether normative, evidentiary, informative, or superseded. No artifact may cite an uninspected source.

## 15. Quality gates

| Gate | Name | Minimum condition |
|---|---|---|
| G0 | Intake | Scope, owner, type, objective |
| G1 | Draft Completeness | Metadata, sections, dependencies, initial traceability |
| G2 | Technical Review | Required technical and specialist reviews |
| G3 | Acceptance | Findings, evidence, authority decision |
| G4 | Release | Version, compatibility, migration, release record |
| G5 | Baseline or LTS | Operational evidence, independence, support, compatibility |

Scores cover purpose and scope (10), completeness (15), clarity (10), consistency (10), traceability (15), risk and security (15), verification and validation (10), maintainability and compatibility (5), extensibility (5), and governance (5).

Minimum scores: G2 75, G3 80, G4 85, G5 90. An open Critical finding, missing authority, missing review, unowned requirement, broken traceability, or expired exception fails regardless of score.

Gates fail when evidence is absent, authority is missing or conflicted, critical risk lacks control or acceptance, requirements cannot be traced, breaking change is unversioned, higher-level artifact is contradicted, required specialist review is absent, or scope is exceeded.

## 16. Governance hierarchy

The proposed hierarchy, subject to constitutional ratification, is:

1. Constitutional Authority: Constitution and amendments.
2. Architecture Authority: Framework and cross-domain coherence.
3. Framework Custodian: Templates, schemas, registers, and process.
4. Domain Authorities: Architecture, requirements, standards, policies, specifications.
5. ADR Authority: Decisions by scope and risk.
6. Risk Authority: Residual risk within limits.
7. Security and Privacy Authorities: Applicable controls and exceptions.
8. Release Authority: Effective releases and baselines.
9. Records Custodian: IDs, history, indexes.
10. Owners and Maintainers: Production and operation.
11. Independent Reviewers: Challenge and evaluation.
12. Contributors: Proposals and evidence.

High-risk author, approver, release authority, and auditor SHOULD be distinct. A governance matrix MUST define authority by type, scope, risk, and lifecycle transition.

Until constitutional governance is ratified, an Interim Architecture Steward may administer IDs and reviews but cannot amend AIOS-0001 or declare constitutional runtime conformance. Interim decisions expire or require ratification.

## 17. Repository architecture

Recommended layout:

    /
    |-- README.md
    |-- CONTRIBUTING.md
    |-- SECURITY.md
    |-- LICENSE
    |-- docs/
    |   |-- constitution/
    |   |-- framework/
    |   |-- architecture/
    |   |-- requirements/
    |   |-- decisions/
    |   |-- standards/
    |   |-- policies/
    |   |-- specifications/
    |   |-- workflows/
    |   |-- evaluations/
    |   |-- tests/
    |   |-- risks/
    |   |-- releases/
    |   |-- guides/
    |   |-- glossary/
    |   |-- reviews/
    |-- templates/
    |-- schemas/
    |-- registers/
    |-- tools/
    |-- records/

The current flat docs directory is acceptable during Draft. Migration MUST preserve IDs and links. Folders represent artifact family, not owner or status. Status is metadata.

Repository checks MUST detect duplicate IDs, invalid metadata, broken links, missing sections, unresolved traceability, invalid lifecycle transitions, unexpired approvals, and stale conformance claims.

## 18. Knowledge evolution and memory

Accepted ADRs, findings, releases, incidents, and supersession history are durable engineering memory and MUST be retained by classification and lifecycle rules.

Source artifacts and derived indexes, summaries, graphs, or reports MUST remain distinguishable. Derived records MUST retain source IDs, versions, generation method, and limitations.

Corrections MUST create change records identifying affected conclusions, tests, releases, risks, and downstream artifacts. Corrections may not silently rewrite history.

Conflicts remain visible until resolved by authority. Supersession must be explicit.

Public engineering memory must exclude secrets and unnecessary personal data. Private records require access, retention, correction, and deletion rules.

## 19. Change, deprecation, and compatibility

Every material change begins with a CHG defining problem, objective, scope, alternatives, affected artifacts, risks, dependencies, compatibility, migration, tests, reviewers, and expected result.

A deprecation record MUST define reason, affected versions, replacement, continued-use risk, notice, support window, migration, owner, and removal condition. Emergency removal requires security, privacy, safety, or legal justification and retrospective review.

Compatibility is declared separately for syntax, data, semantics, authority, privacy, errors, operations, governance, and migration. Migration MUST define preconditions, transformation, validation, rollback or compensation, data and provenance preservation, owner, and completion evidence.

Superseded artifacts remain readable and linked. Supersession is not deletion.

## 20. Open-source collaboration and scale

Contributions MUST identify purpose, scope, author, provenance, dependencies, tests, documentation impact, security and privacy impact, compatibility, and proposed lifecycle.

Good-faith contributors may challenge requirements, decisions, reviews, and governance. Security issues require protected disclosure, severity, scope, containment, owner, remediation, release communication, and post-incident review.

A fork may use code but MUST NOT claim AIOS conformance or use a conformance mark without satisfying the active profile. An incompatible fork must identify divergence, framework version, and governance authority.

At 100 contributors, central review may work. At 1,000, delegated domains, automated checks, queues, and appeals are required. At 10,000, federated governance, conformance registry, independent security response, succession, and dispute resolution are mandatory.

## 21. Independent implementation test

The framework does not require identical implementations. It requires equivalent obligations, traceability, review evidence, interfaces, risk controls, and acceptance meaning.

Two teams are compatible when they use unambiguous IDs and types, satisfy the same fields, preserve relationship types, produce equivalent conformance meaning, make comparable release claims, and declare differences.

A fresh team using only the framework, templates, glossary, and examples should produce the same identity, lifecycle interpretation, traceability categories, gate method, and conformance structure. If reasonable teams disagree, clarify the framework or create an ADR.

## 22. Future evolution

The stable core is artifact identity, lifecycle, versioned semantic change, traceability, evidence-based acceptance, authority, separation of duties, risk ownership, review and release records, conformance scope, and preservation of superseded history.

Extensions may add subtypes, domain profiles, review methods, scoring dimensions, tools, evidence formats, conformance tests, delegated governance, and support models. Each extension declares whether it is additive, compatible, experimental, or breaking.

A framework amendment requires CHG and ADR containing problem, proposed rule, alternatives, impact, migration, compatibility, affected templates and profiles, evidence, and approval by the Architecture Authority. Changes affecting constitutional authority require Constitutional Authority approval.

## 23. Framework Decision Records

Every framework decision record MUST include purpose, design rationale, trade-offs, failure modes, alternatives considered, future extensibility, dependencies, and acceptance criteria.

### FDR-001 - Artifact graph

Purpose: Make relationships between intent, requirements, architecture, decisions, tests, risks, releases, and operations explicit.  
Design rationale: Typed relationships preserve causality.  
Trade-offs: More metadata and maintenance.  
Failure modes: False, stale, or complex links.  
Alternatives considered: Directory-only, wiki-only, central database.  
Future extensibility: New relationship types.  
Dependencies: Sections 3, 8, 14, 17.  
Acceptance criteria: A sample release is traceable from requirement to release.

### FDR-002 - Stable identity

Purpose: Preserve identity across repository and tool changes.  
Design rationale: Paths and ownership change; IDs should not.  
Trade-offs: ID registry and duplicate checks.  
Failure modes: Duplicate IDs and stale aliases.  
Alternatives considered: Path, title, database-only identity.  
Future extensibility: Federated ID registries.  
Dependencies: Sections 4 and 17.  
Acceptance criteria: Moving a file preserves ID, links, and history.

### FDR-003 - Evidence-bearing lifecycle

Purpose: Prevent unreviewed artifacts becoming effective.  
Design rationale: Status without entry and exit criteria is only a label.  
Trade-offs: Recorded transitions take time.  
Failure modes: Gate theatre or emergency bypass.  
Alternatives considered: Free-form status or task state.  
Future extensibility: Domain states without deleted history.  
Dependencies: Sections 5, 11, 15.  
Acceptance criteria: Every released artifact has state history.

### FDR-004 - Bidirectional traceability

Purpose: Connect requirements to design, implementation, evidence, and release.  
Design rationale: One-way coverage hides orphaned design.  
Trade-offs: Matrix maintenance and tooling.  
Failure modes: Link inflation and circular graphs.  
Alternatives considered: Test-only coverage or narrative review.  
Future extensibility: New relationship types and graph views.  
Dependencies: Section 8.  
Acceptance criteria: No released requirement is unowned or unverified.

### FDR-005 - Profile conformance

Purpose: Make AIOS Compliant bounded, testable, and revocable.  
Design rationale: Universal claims hide scope.  
Trade-offs: Profile and evidence burden.  
Failure modes: Fragmentation and stale claims.  
Alternatives considered: Principles-only, central certification, one profile.  
Future extensibility: Composed versioned profiles.  
Dependencies: Sections 10, 11, 15.  
Acceptance criteria: Public evidence distinguishes passing and failing claims.

### FDR-006 - Risk-proportionate review

Purpose: Apply enough control without identical process for every change.  
Design rationale: Editorial and physical authority changes differ.  
Trade-offs: Classification disputes.  
Failure modes: Under-classification and review shopping.  
Alternatives considered: One process, owner discretion, cost-only score.  
Future extensibility: Domain risk factors.  
Dependencies: Sections 11, 12, 15.  
Acceptance criteria: Sample changes receive explainable review paths.

### FDR-007 - Separation of duties

Purpose: Prevent one actor controlling high-risk creation, approval, release, and audit.  
Design rationale: Independent challenge controls error and abuse.  
Trade-offs: Slower decisions and staffing needs.  
Failure modes: Nominal independence or emergency bypass.  
Alternatives considered: Single owner, automation, universal consensus.  
Future extensibility: Delegated equivalent separation.  
Dependencies: Sections 12, 16, 20.  
Acceptance criteria: High-risk release has distinct roles or approved exception.

### FDR-008 - Immutable baselines

Purpose: Provide stable references while permitting evolution.  
Design rationale: Rewriting released history destroys reproducibility.  
Trade-offs: Parallel versions and migrations.  
Failure modes: Baseline fragmentation or unmaintained compatibility.  
Alternatives considered: Rolling documents and in-place edits.  
Future extensibility: LTS and domain baselines.  
Dependencies: Sections 5, 6, 19.  
Acceptance criteria: Released baseline remains reproducible after revision.

### FDR-009 - Repository family layout

Purpose: Scale artifact discovery without coupling identity to folders.  
Design rationale: Flat directories become difficult to navigate.  
Trade-offs: Migration and index tooling.  
Failure modes: Broken links or duplicate locations.  
Alternatives considered: Flat docs, team folders, wiki navigation.  
Future extensibility: Federated repositories.  
Dependencies: Sections 3, 4, 17.  
Acceptance criteria: Contributor locates artifact by type, ID, and status.

### FDR-010 - Framework before runtime conformance

Purpose: Establish trustworthy engineering control before runtime compliance claims.  
Design rationale: Uncontrolled requirements and evidence cannot enforce runtime contracts.  
Trade-offs: Slower initial implementation.  
Failure modes: Documentation bypass or premature claims.  
Alternatives considered: Implement first or runtime-only conformance.  
Future extensibility: Lighter profiles after operational evidence.  
Dependencies: Sections 1, 10, 13, 15.  
Acceptance criteria: First runtime claim references released framework profile and complete evidence.

## 24. Adoption roadmap

### Phase 0 - Draft control

Record draft status, assign interim custodian with expiry, create artifact, ID, decision, risk, and review registers, apply metadata to existing documents, and reject conformance claims until profiles exist.

Exit: Every open question has an owner and state.

### Phase 1 - Minimum governance

Ratify taxonomy, IDs, lifecycle, metadata, severities, templates, authority matrix, appeal path, duplicate-ID checks, and metadata checks.

Exit: A contributor can create and review a valid document.

### Phase 2 - Traceability and gates

Create relationship schemas, map AIOS-0001 findings to CHG and ADR records, implement gate records, calibrate scores, and publish the first document conformance report.

Exit: A document demonstrates bidirectional traceability and a gate decision.

### Phase 3 - Repository and evidence

Migrate to artifact-family folders, add link, lifecycle, and profile checks, run an EWP through G0-G4, and publish a baseline with migration evidence.

Exit: Two independent artifacts pass the same document profile.

### Phase 4 - Scale and ratification

Run contributor scale tests, complete independent framework, security/privacy, and governance reviews, resolve blockers, approve FDRs, and submit AIOS-0000A for constitutional ratification.

## 25. Success metrics

Measure metadata completeness, bidirectional requirements coverage, ADR-before-implementation rate, unowned finding count and age, release evidence completeness, closure time by severity, conformance revocations, broken links, duplicate IDs, escaped defects caused by missing traceability, review independence, migration success, contributor time to first accepted change, review queue age, recurring debt, and maintainer sustainability.

Metrics MUST be interpreted with scope, uncertainty, and incentives. The framework MUST NOT reward documentation volume, unnecessary process, hidden findings, or rapid closure without evidence.

## 26. Open questions

1. What constitutional authority will ratify AIOS-0000A and appoint the permanent Architecture Authority?
2. What legal structure will own the AIOS name, conformance mark, and public repositories?
3. Which repository automation is mandatory for the first baseline?
4. Should high-risk profiles require a score above the general minimum?
5. Which fields need machine-readable schemas in v0.1 versus v1.0?
6. What support window applies to released documents, standards, and profiles?
7. Which reviews may be delegated to domain authorities?
8. What data may be retained in public review, incident, and decision records?
9. How will external implementations register conformance and appeal revocation?
10. What evidence is required for LTS declaration?

Open questions may remain in Draft only when each has an owner, decision state, and target milestone. Authority, conformance, traceability, security, privacy, compatibility, and release-integrity questions block baseline.

## 27. Closing statement

AIOS-0000A defines the engineering language of AIOS. It does not require identical implementations. It makes intent, authority, requirements, decisions, risks, evidence, interfaces, tests, acceptance, releases, and changes understandable and comparable across contributors and generations.

The framework succeeds when it makes good engineering easier, unsafe ambiguity visible, institutional knowledge durable, and authority scalable without becoming hidden.

Status: Draft for Architectural Review.
