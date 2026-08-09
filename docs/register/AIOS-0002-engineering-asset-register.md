# AIOS-0002 — Engineering Asset Register & Master Index

**Document type:** Release Engineering Specification  
**Document status:** Draft for Release Architecture Review  
**Document version:** 0.2.0  
**Proposed canonical identifier:** AIOS-0002  
**Authority at this stage:** Proposed release-engineering control document  
**Applies to:** AIOS repository assets, release branches, release baselines, and controlled external references
**Updated date:** 2026-08-09  
**Change reference:** RR-001 controlled registration record set; no constitutional, authority-routing, or architecture change  
**Normative status:** Asset Register control specification; metadata authority, not release authorization  
**Lifecycle state:** Draft / Under Release Architecture Review / Future  
**Owning role:** Records and Asset Register Custodian  
**Reviewing role:** Independent Review Authority  
**Records custodian:** Records and Asset Register Custodian  
**Approval authority:** Technical Steering Committee for Register control and baseline disposition  

This specification defines the canonical Engineering Asset Register and the Master Index for AIOS. It is an architectural specification only. It defines information, authority, lifecycle, naming, traceability, quality, and governance rules. It does not prescribe software, a storage engine, an automation implementation, a data interchange format, or a repository service.

## 1. Purpose

The Engineering Asset Register is the authoritative inventory of AIOS engineering assets. It establishes the identity, ownership, lifecycle, relationships, release relevance, and quality state of every governed asset.

The Master Index is the primary human navigation surface and controlled projection of the Register. It makes the repository discoverable without becoming a second source of truth.

The register exists to answer, deterministically:

- What assets exist?
- Which asset is authoritative?
- Who owns and maintains it?
- Which version is valid?
- What has reviewed or approved it?
- Which release or branch uses it?
- What does it depend on, implement, extend, supersede, or verify?
- What risk, quality, and support obligations remain?

The design objective is durable engineering control. It must remain useful when AIOS has thousands of assets, many contributors, several implementation languages, multiple AI providers, and concurrent release branches.

**Rationale.** A repository can contain files without containing an engineering system. Registration turns files into governed assets and makes omissions, stale references, and release ambiguity visible.

## 2. Scope

This specification covers:

- Engineering documents and specifications.
- Architecture, requirements, standards, governance, and ADR assets.
- Reviews, evaluations, test specifications, and evidence records.
- Implementations, examples, reference material, research, roadmaps, and release artifacts.
- Security, operations, incident, and support assets.
- Archived, superseded, removed, and externally maintained assets that remain relevant to AIOS history or control.
- Asset identity across branches, versions, release baselines, and repository locations.
- Cross-references, dependency relationships, ownership, approval, and release readiness.

This specification does not define:

- Runtime software architecture.
- A database schema or API.
- A serialization format such as YAML or JSON.
- Git hosting policy beyond the asset controls needed for registration.
- Detailed content requirements for each individual specification type.
- Legal, medical, financial, or safety certification.

**Boundary rule.** A file, directory-level artifact, external artifact, or release evidence item is in scope when AIOS relies on it to make, justify, implement, verify, operate, govern, or communicate an engineering decision.

**Assumption.** The AIOS repository is the primary authoritative workspace, but assets may be distributed across repositories or controlled external systems.

**Constraint.** AIOS v0.1 may use a manually maintained register and index. The architecture must not depend on an automation platform being available.

## 3. Objectives

The register and index shall:

1. Provide one stable identity for every governed asset.
2. Prevent duplicate, ambiguous, or silently replaced assets.
3. Support deterministic discovery by identifier, class, domain, owner, state, release, and relationship.
4. Preserve traceability from intent to requirements, architecture, implementation, testing, evaluation, release, and operations.
5. Separate document review, release applicability, and version history.
6. Make ownership and approval authority explicit.
7. Support open-source contribution and enterprise separation of duties.
8. Allow multiple implementations and providers to coexist without losing comparability.
9. Make release readiness assessable from evidence rather than convention.
10. Preserve history when assets are renamed, moved, superseded, archived, or removed.
11. Permit future tooling without making tooling the source of authority.
12. Provide measurable repository health signals.

**Success condition.** A new contributor or release owner can identify the authoritative asset, its current version, its accountable owners, its dependencies, and its release status without relying on personal knowledge.

## 4. Design Principles

| Principle | Rule | Rationale |
|---|---|---|
| Single authority | The Asset Register is authoritative for identity and governance metadata. | Prevents competing inventories. |
| Stable identity | An asset identifier is never reused for a different asset. | Preserves history and prevents misleading references. |
| Views are projections | The Master Index and category indexes expose Register data; they do not override it. | Enables navigation without data divergence. |
| Determinism | Classification, naming, state transitions, and required fields use controlled rules. | Makes review and automation possible later. |
| Orthogonal states | Review state, release state, registration status, and version are separate. | Prevents an approved draft from being mistaken for a released asset. |
| Explicit authority | Author, reviewer, maintainer, architecture owner, release owner, and governance authority are distinct roles. | Reduces conflicts of interest and hidden decisions. |
| Traceability first | Claims, requirements, decisions, implementations, tests, evaluations, and releases are linked. | Makes impact and evidence assessable. |
| Evidence before assertion | Release and conformance claims require recorded evidence. | Reduces optimistic or untestable claims. |
| Immutable history | Published history is retained even when a successor becomes current. | Supports audit, recovery, and learning. |
| Proportionate control | Review depth and evidence scale with risk and release impact. | Avoids both bureaucracy and under-control. |
| Human readability | The system remains understandable from ordinary repository documents. | Supports contributors without specialized tools. |
| Machine readiness | Values and relationships are constrained enough for future tooling. | Enables reliable indexing and validation later. |
| Provider neutrality | AI providers, model families, languages, and hosting systems are attributes, not identity. | Prevents vendor-specific identity fragmentation. |
| Open governance | Public contribution and enterprise confidentiality can use the same control model. | Allows one architecture across deployment contexts. |
| Fail closed for release | Missing identity, ownership, required review, or critical evidence blocks release. | Makes omissions visible before they become operational debt. |

**Trade-off.** Controlled vocabulary and mandatory metadata increase contributor effort. The benefit is lower long-term search, review, migration, and release cost. AIOS should keep the mandatory minimum small enough for useful early drafts and increase evidence requirements with risk and release state.

## 5. Repository Asset Philosophy

An AIOS asset is a governed unit of engineering meaning, not merely a file. A single asset may consist of one document, a document with evidence, an implementation component, an evaluation package, or a release record whose parts must remain together for interpretation.

The following rules apply:

- Every governed asset has one canonical identifier.
- Every governed asset has one canonical location or an explicit external location.
- A directory is not an asset unless it has a registered purpose, owner, and lifecycle.
- A draft may be registered before it is complete.
- Scratch notes, editor backups, generated caches, and private working material are not governed assets unless they influence a controlled decision or are promoted into the repository.
- External content is not copied into AIOS merely to create an identity. It is registered as an external reference with provenance, access conditions, and an accountable AIOS owner.
- Generated views are not authoritative unless the Register explicitly records them as release artifacts.
- A file move is a location change, not a new asset, when its identifier and meaning remain stable.
- A meaningful change of scope, purpose, or authority creates a new asset or a controlled successor rather than silently mutating history.
- Deletion from the working tree does not erase the Register record.

**Rationale.** Treating all relevant artifacts as governed assets prevents important evidence from becoming invisible simply because it does not look like a traditional document.

**Risk.** Over-registering ephemeral material creates noise and contributor resistance. The promotion rule limits registration to artifacts that influence AIOS decisions, implementation, release, or operations.

## 6. Canonical Asset Lifecycle

The lifecycle has four distinct dimensions.

**Registration status**

Proposed, Registered, Withdrawn, or Removed from the active repository inventory. Registration status answers whether the asset has a valid identity and record.

**Review state**

Draft, Under Review, Approved, Rejected, Deprecated, Archived, or Superseded. Review state answers whether the content is acceptable and whether it remains the preferred authority.

**Release state**

Planned, Current, Future, Legacy, or Removed. Release state answers how the asset relates to a release baseline or support window.

**Version**

The content revision of a particular asset identity. Version answers which revision is being discussed.

The canonical lifecycle is:

1. An asset is proposed or discovered.
2. A class, domain, owner, and identifier are assigned.
3. The asset becomes Registered with minimum metadata.
4. The asset is developed in Draft.
5. The asset enters Under Review with declared evidence and reviewers.
6. The asset becomes Approved or Rejected.
7. An approved asset may become Planned, Current, Future, or Legacy for a release.
8. A successor may mark the earlier asset Superseded.
9. An asset may become Deprecated, Archived, or Removed according to retention and release rules.

These dimensions are not interchangeable. A Draft asset may be Future. An Approved asset may be Planned. A Superseded asset may be Legacy. An Archived asset may be retained for audit but have Release State Removed.

**Transition controls.**

- No asset may enter Under Review without an owner, reviewer, scope, version, and review criteria.
- No asset may enter Approved without recorded review disposition.
- No asset may enter Current without Approved review state and release evidence.
- No asset may be marked Superseded without identifying the successor or explicit reason no successor exists.
- No asset may be Archived or Removed without a retention decision and an audit trail.
- Reopening an approved asset creates a new version and returns the review state to Draft or Under Review as appropriate.

**Rationale.** Separating the axes prevents common failures such as treating a draft as a release commitment or treating an old but still supported asset as deleted.

## 7. Asset Registration Workflow

The standard workflow is:

| Stage | Required action | Exit condition |
|---|---|---|
| Intake | Identify the artifact, purpose, source, and intended use. | The artifact is classified as governed or non-governed. |
| Classification | Select the asset class, subtype, domain, and risk level. | Controlled vocabulary values are assigned. |
| Identity | Reserve or confirm the identifier and canonical title. | No duplicate or reused identifier exists. |
| Minimum record | Assign owners, location, version, review state, release state, and relationships known at intake. | The asset is Registered. |
| Authoring | Create or update the asset and maintain required references. | Draft content satisfies its class requirements. |
| Review | Record reviewers, findings, evidence, decisions, and exceptions. | Review state is Approved or Rejected. |
| Release assessment | Determine release membership, dependency readiness, support obligations, and risks. | Release owner records a decision. |
| Publication | Place the approved asset at its canonical location and update controlled views. | Master Index and relevant category indexes agree with the Register. |
| Maintenance | Monitor ownership, links, versions, dependencies, and support window. | Metadata remains current. |
| Retirement | Deprecate, supersede, archive, or remove with reason and successor information. | Historical traceability remains intact. |

The contributor or asset owner is responsible for proposing complete information. The Register Custodian verifies identity, controlled values, and referential integrity. Reviewers assess content. The Release Owner decides release inclusion. These duties may be combined for low-risk drafts but shall be separated for high-risk or release-critical assets.

**Fast path.** A small, low-risk contribution may enter Registered and Draft with a lightweight review. It still requires a valid identifier, owner, location, and minimum cross-references before merge or publication.

**Emergency path.** An emergency asset may be registered with an explicit exception, temporary owner, and retrospective review deadline. Emergency treatment does not remove the requirement for a permanent record.

## 8. Asset Classification Taxonomy

Asset class is a controlled value. Subtype and domain provide detail without creating uncontrolled identifier variants.

| Class code | Asset class | Typical subtypes | Primary purpose |
|---|---|---|---|
| GOV | Governance | policy, charter, control, role definition, operating rule | Defines authority and project governance. |
| ARC | Architecture | architecture, model, boundary, interface, architecture review | Defines system structure and design constraints. |
| REQ | Requirements | business, user, functional, non-functional, compliance | States outcomes, constraints, and acceptance needs. |
| REV | Review | architecture, design, security, release, code, operational | Records independent examination and disposition. |
| STD | Standard | terminology, coding, interface, documentation, conformance | Defines repeatable rules and conventions. |
| SPC | Specification | feature, protocol, behavior, integration, service | Defines an implementable or verifiable target. |
| REF | Reference | glossary, catalog, external reference, explanatory note | Provides controlled reference information. |
| IMP | Implementation | reference implementation, provider adapter, library, deployment | Records a concrete implementation of an approved intent. |
| EXM | Example | tutorial, scenario, sample configuration, demonstration | Makes an approved concept understandable or testable. |
| EVA | Evaluation | benchmark, assessment, experiment, comparison | Records measured performance, quality, or suitability. |
| TST | Testing | test plan, test specification, test evidence, acceptance | Defines or records verification and validation. |
| RSH | Research | investigation, literature review, hypothesis, experiment design | Records uncertain or exploratory work. |
| RDM | Roadmap | objective, milestone, initiative, capacity plan | States intended future change and sequencing. |
| REL | Release | release plan, baseline, notes, compatibility record | Defines or records a releasable state. |
| SEC | Security | threat assessment, control, exception, incident analysis | Governs security, privacy, and abuse resistance. |
| OPS | Operations | runbook, support model, monitoring, incident, continuity | Governs operation and support of released assets. |
| ADR | Architecture Decision Record | decision, rejected option, decision reversal | Records a consequential decision and its rationale. |
| WPK | Work Package | engineering work package, task group, delivery package | Groups bounded work and its acceptance evidence. |
| FWK | Framework | meta-framework, process framework, lifecycle framework | Defines how AIOS engineering is performed. |
| CON | Constitution | project constitution, foundational principles | Defines the highest project-level commitments. |
| EXT | External | external standard, dependency, supplier artifact | Identifies material content outside the AIOS repository. |
| ARV | Archive | archived snapshot, superseded record, retention item | Provides explicit historical access and retention. |

Additional classes may be introduced only through governance approval, a documented collision analysis, and an update to the controlled vocabulary. A class code is not a team name, product name, provider name, or release name.

**Rationale.** A two-level taxonomy gives stable top-level navigation while allowing new subtypes without renaming identifiers.

**Extension point.** Future classes may include DATA, EDU, LEG, or FIN if AIOS governance determines that their control obligations differ materially from existing classes.

## 9. Asset Identifier Standard

Every governed asset shall have exactly one canonical identifier.

### 9.1 Canonical form

For all new non-foundational assets, the identifier form is:

AIOS-CLASS-DOMAIN-SERIAL

The components are:

| Component | Rule | Example |
|---|---|---|
| AIOS | Fixed project namespace. | AIOS |
| CLASS | One controlled class code from Section 8. | ADR, REV, IMP |
| DOMAIN | Controlled namespace of two to twelve uppercase letters. | CORE, RUNTIME, SECURITY |
| SERIAL | Six decimal digits, allocated sequentially within CLASS and DOMAIN. | 000001 |

Examples:

- AIOS-ADR-CORE-000001
- AIOS-REV-ARCH-000001
- AIOS-IMP-RUNTIME-000001
- AIOS-TST-SECURITY-000001
- AIOS-RDM-PLATFORM-000001

### 9.2 Foundational identifiers

The following identifiers are reserved for the existing foundational series:

- AIOS-0000A for the architecture framework.
- AIOS-0001 for the constitution.
- AIOS-0002 for this Engineering Asset Register and Master Index specification.

These identifiers are reserved root assets, not a general-purpose numbering pattern. No new asset may use the root form without an explicit governance decision.

Existing filenames that begin with a reserved root prefix but represent another class shall be migrated to a typed identifier. For example, an architecture review currently named AIOS-0001-architecture-review may receive AIOS-REV-ARCH-000001 while the old name remains a temporary alias until references are reconciled.

### 9.3 Allocation rules

- Identifiers are allocated by the Register Custodian or an approved delegated maintainer.
- The next serial is allocated within the selected class and domain.
- A serial is never reused, including after rejection, withdrawal, archive, or removal.
- Class and domain are identity attributes. A change in either requires a controlled migration or successor decision.
- Titles may change without changing the identifier when meaning and authority remain stable.
- Provider, language, branch, release, status, date, and owner are not identifier components.
- Identifiers are case-insensitive for comparison but shall be written in uppercase.
- File names should use identifier, short title, and the approved document extension.
- Human-friendly titles may contain spaces; identifiers may not.
- An alias may preserve a historical filename, but an alias is never a second identity.

**Rationale.** The typed form supports deterministic grouping, global uniqueness, stable hyperlinks, and future indexing without embedding volatile project facts in identity. Six-digit serials prevent identifier exhaustion for a class and domain while remaining readable.

**Trade-off.** A structured identifier is less memorable than an informal title. The Master Index therefore supports title and full-text navigation while retaining the identifier as the authority.

**Risk.** Incorrect early classification can create misleading identifiers. The migration rule permits a controlled class or domain correction while preserving the original identity, history, alias, and reason.

## 10. Required Metadata

The following is the mandatory field catalogue for every registered asset. It describes governance information, not a database implementation schema. A field may be represented in a document header, a register table, an index entry, or a future tool, provided the meaning remains unchanged.

| Field | Required rule | Rationale |
|---|---|---|
| Asset identifier | Present, unique, immutable, and allocated from the standard. | Establishes stable identity. |
| Title | Concise, meaningful, and unique enough within its domain. | Supports human discovery. |
| Asset class | One controlled class value. | Determines lifecycle and index obligations. |
| Asset subtype | Controlled or approved descriptive subtype. | Distinguishes different artifacts in one class. |
| Domain | Controlled domain namespace. | Supports ownership and navigation without changing identity semantics. |
| Purpose summary | One short statement of why the asset exists. | Prevents ambiguous ownership and duplicate assets. |
| Scope | Included subject matter, consumers, and boundaries. | Enables impact assessment. |
| Exclusions | Explicitly stated non-goals where ambiguity is likely. | Prevents accidental authority expansion. |
| Author | Person or accountable group that created the current version. | Preserves authorship and contribution history. |
| Maintainer | Person or group responsible for ongoing correctness. | Ensures the asset does not become orphaned. |
| Reviewer | Named person or group responsible for review. | Makes independent examination accountable. |
| Architecture owner | Authority for architectural coherence and exception handling. | Connects the asset to system-level design authority. |
| Release owner | Authority for release inclusion and release evidence. | Separates publication from content authorship. |
| Governance authority | Body or role with authority to approve the asset class. | Prevents approval by an unauthorised role. |
| Review state | One state from Section 12. | Shows content acceptance and authority status. |
| Release state | One state from Section 13. | Shows release applicability and support posture. |
| Registration status | Proposed, Registered, Withdrawn, or Removed. | Shows whether the inventory record is active. |
| Asset version | Version using the project versioning rule. | Identifies the exact content revision. |
| Created date | Date of first registration. | Establishes history and age. |
| Updated date | Date of the latest material change. | Supports freshness checks. |
| Effective date | Date from which approved authority applies, when relevant. | Separates publication from applicability. |
| Canonical location | Repository path or controlled external location. | Identifies where authoritative content is found. |
| Repository and branch | Repository identity and branch or release track. | Resolves location across concurrent lines of work. |
| License and provenance | License, origin, contributors, and material external sources. | Supports legal, attribution, and reproducibility needs. |
| Access classification | Public, internal, confidential, restricted, or approved equivalent. | Supports open-source and enterprise controls. |
| Risk classification | Impact and risk tier with rationale. | Determines review and evidence depth. |
| Dependencies | Registered assets and external prerequisites required for use. | Enables impact analysis and release checks. |
| Relationships | Typed links to related assets. | Preserves the engineering graph. |
| Requirements traceability | Parent requirements, acceptance criteria, or source intent where applicable. | Connects delivery to need. |
| Review record | Review identifier, date, findings, decision, and exceptions. | Provides auditable approval evidence. |
| Release membership | Releases or baselines in which the asset is planned, current, future, legacy, or removed. | Makes release impact explicit. |
| Support window | Expected maintenance, compatibility, or retention period. | Prevents unsupported assets being treated as current. |
| Integrity reference | Verifiable content or source revision reference for released assets. | Detects silent replacement or mismatch. |
| Change history | Material changes, version changes, and disposition history. | Preserves why the asset changed. |
| Open issues | Unresolved findings, assumptions, risks, and planned corrections. | Prevents known uncertainty from being hidden. |
| Conformance claim | Applicable conformance profile and evidence status, when relevant. | Prevents unsupported compatibility claims. |

The fields Author, Reviewer, Maintainer, Release Owner, and Architecture Owner are mandatory role slots even when one person temporarily fills more than one slot. A combined role shall be recorded explicitly, not inferred.

**Minimum registration record.** Before an asset leaves intake, it must have an identifier, title, class, subtype, domain, purpose, scope, author, maintainer, reviewer, architecture owner, review state, release state, version, canonical location, access classification, risk classification, and known relationships.

**Risk-proportionate metadata.** External provenance, integrity references, detailed support windows, conformance claims, and release evidence may be marked not applicable only with an explicit rationale.

## 11. Ownership Model

Ownership is a set of accountable responsibilities, not a single author field.

| Role | Accountability | Must not be confused with |
|---|---|---|
| Author | Produces the current asset version and responds to content questions. | Final approver. |
| Reviewer | Examines content against criteria and records findings. | Author or release owner by default. |
| Maintainer | Keeps the asset accurate, linked, discoverable, and current. | One-time contributor. |
| Release Owner | Decides whether the asset is ready for a release or baseline. | Content owner or repository administrator. |
| Architecture Owner | Ensures the asset fits the approved architecture and resolves architectural conflicts. | Project manager. |
| Governance Authority | Approves policy, standards, or exceptions within its delegated authority. | Any interested reviewer. |
| Register Custodian | Controls identity allocation, controlled vocabulary, and index integrity. | Owner of the asset content. |
| Risk Owner | Accepts, transfers, mitigates, or rejects material risk. | Reviewer who merely identifies risk. |
| Security or Privacy Owner | Assesses security, privacy, misuse, and access implications when relevant. | General reviewer. |
| Consumer | Represents a group that relies on the asset. | Accountable owner. |

**Separation-of-duties rules.**

- A contributor may author and maintain an asset.
- A reviewer should be independent of the author for release-critical or high-risk assets.
- A release owner may reject release inclusion even when the asset is Approved.
- The Architecture Owner may require an ADR, architecture review, or successor when a change affects architectural boundaries.
- The Register Custodian may reject an invalid registration record but may not silently alter substantive content.
- Governance approval is required for changes to controlled vocabulary, identifier policy, role authority, or release gates.

**Team ownership.** A team may be the accountable owner, but at least one named person must be the current contact for active assets. When a person leaves, the Maintainer role transfers before the asset becomes unowned.

**Rationale.** Explicit role separation is necessary for open-source trust, enterprise auditability, and reliable release decisions.

## 12. Review States

Review state describes content disposition and authority.

| State | Meaning | Required condition |
|---|---|---|
| Draft | Work is incomplete or not yet submitted for formal review. | Owner and scope exist; approval is not implied. |
| Under Review | The declared review is active and findings are being collected. | Reviewers, criteria, version, and due date are recorded. |
| Approved | Required review is complete and the version is accepted for its stated scope. | Decision, evidence, findings, and authority are recorded. |
| Rejected | The reviewed version is not accepted for its stated purpose. | Reason and next action are recorded. |
| Deprecated | The asset remains identifiable but should not be used for new work. | Replacement, reason, or retirement plan is recorded. |
| Archived | The asset is retained for history, audit, or reference and is not active authority. | Retention and retrieval information are recorded. |
| Superseded | A newer or different asset is the preferred authority. | Successor relationship and effective boundary are recorded. |

Review states are not release states. Approved does not mean Current. Deprecated does not mean Removed. Archived does not mean deleted.

**Transition rules.**

- Draft to Under Review requires a complete review package.
- Under Review to Approved or Rejected requires a recorded disposition.
- Approved to Draft or Under Review requires a new version and a reason for reopening.
- Approved to Deprecated requires a replacement decision or retirement justification.
- Approved or Deprecated to Superseded requires a successor link.
- Any active state to Archived requires a retention decision.
- Rejected content may be revised and resubmitted as a new version of the same asset when its purpose remains stable.
- A rejected asset may not be treated as approved by copying it into another location without a new registered identity or explicit supersession decision.

**Rationale.** Review state expresses epistemic and governance status; it is intentionally independent from operational release status.

## 13. Release States

Release state describes an asset's relationship to a release baseline or support line.

| State | Meaning | Required condition |
|---|---|---|
| Planned | Intended for a named release or baseline but not yet current. | Release owner, target release, and readiness conditions are known. |
| Current | The approved asset is authoritative for an active release or baseline. | Approval, dependency readiness, release evidence, and support owner exist. |
| Future | Relevant to a future direction but not committed to an active release. | Target horizon or roadmap relationship is recorded when known. |
| Legacy | Retained for an older supported or historically significant line. | Support or retention boundary is explicit. |
| Removed | No longer included in an active release or supported line. | Removal reason, date, and successor or retention decision are recorded. |

Release state is assigned per release line when branches or baselines differ. An asset may be Current for one release and Legacy for another, but the applicable release relationship must be explicit.

**Transition rules.**

- Planned may become Current, Future, Legacy, or Removed.
- Future may become Planned, Current, Legacy, or Removed.
- Current may become Legacy when replaced for a supported older line, or Removed when no longer supported.
- Legacy may become Removed after the support or retention boundary ends.
- Removed may not return to Current without a documented reactivation review and compatibility assessment.
- No asset may be Current if its Review State is Draft, Under Review, Rejected, Archived, or Deprecated.

**Rationale.** Release state prevents the repository from presenting one undifferentiated notion of currentness when branches, products, or support windows differ.

## 14. Version Traceability

Asset identity and asset version are separate.

The default version scheme is MAJOR.MINOR.PATCH:

- MAJOR changes alter purpose, authority, compatibility, or externally observable meaning.
- MINOR changes add compatible scope, detail, evidence, or capability without invalidating existing references.
- PATCH changes correct errors, improve clarity, or update non-substantive metadata without changing meaning.

A version change shall record:

- Previous version.
- New version.
- Change summary.
- Reason and affected scope.
- Author and date.
- Review state transition.
- Affected dependencies and relationships.
- Affected releases or branches.
- Whether an ADR, review, test, or migration is required.

A material change may preserve the same identifier when the asset remains the same authority. A changed purpose, ownership boundary, class, or independent approval obligation may require a successor asset.

For each released version, the Register shall be able to identify:

- The exact source revision or integrity reference.
- The release and branch in which it was used.
- The review and approval evidence.
- The dependencies and required versions.
- The superseded or successor version.
- The known limitations and open issues at release.

**Root-series rule.** AIOS-0000A, AIOS-0001, and AIOS-0002 remain stable root identities. Their revisions are tracked as versions, not new root identifiers.

**Trade-off.** Retaining complete version history increases documentation volume. It is necessary for reproducibility, incident analysis, and enterprise audit, and can be summarized by views without deleting the underlying history.

## 15. Dependency Mapping

A dependency is a condition required for an asset to be correctly interpreted, implemented, verified, released, or operated.

Dependencies shall be recorded with:

- Source asset.
- Target asset or external reference.
- Dependency type.
- Required version or compatibility boundary.
- Reason for dependency.
- Required, optional, or conditional status.
- Validation or verification method.
- Owner responsible for monitoring the dependency.
- Known failure or incompatibility consequence.

Dependency types include normative dependency, implementation dependency, evidence dependency, release dependency, operational dependency, security dependency, and external dependency.

Dependency rules:

- Dependencies point from the dependent asset to the prerequisite.
- Every required dependency must resolve to a registered asset or a registered external reference.
- A missing, removed, or incompatible required dependency blocks release unless an approved exception exists.
- Dependency cycles are prohibited for normative, implementation, release, and supersession relationships unless the relationship is explicitly classified as a mutual protocol or peer relationship.
- Optional dependencies must not be presented as required.
- A provider, language runtime, model, or external service is a dependency when the asset cannot meet its stated scope without it.
- Dependency changes require impact assessment and may trigger review, testing, security review, or release reassessment.

**Rationale.** Explicit dependencies make change impact and release sequencing visible. This is more reliable than relying on directory proximity or contributor memory.

**Risk.** Excessively fine-grained dependencies create maintenance burden. Record dependencies that affect correctness, compatibility, security, release, support, or decision validity; do not record incidental reading order.

## 16. Cross Referencing Rules

Cross-references shall use the canonical asset identifier as the primary reference. A filename, title, URL, or branch name may be included for navigation but cannot replace the identifier.

Rules:

- Every internal reference names the target identifier and relationship type when the relationship is material.
- References to a specific revision include the asset version or release baseline.
- References to a moving current version identify the release line or state rather than relying on an unqualified word such as latest.
- A reference to an external asset identifies its registered EXT record, source, provenance, access condition, and observation date.
- Links shall resolve to the canonical location or an approved stable alias.
- A moved asset retains its identifier; all links are updated or the old location is retained as an alias during migration.
- A superseded asset remains linkable and identifies its successor.
- Cross-references shall not point to unregistered assets.
- A reference from a release artifact to a draft is permitted only when the draft is explicitly declared as planned or future and the release limitation is visible.
- Review findings shall identify the affected asset identifier and version.
- Requirements, architecture, implementation, evaluation, and testing claims shall be traceable in both directions where useful. The source asset is authoritative; inverse lists are navigational views.

**Broken-link rule.** A broken required reference is a quality finding and a release blocker when the target is needed for interpretation, implementation, verification, security, or support.

**Rationale.** Identifiers survive file moves, title edits, and repository reorganization, while human-readable links preserve usability.

## 17. Relationship Model

Relationships are typed edges between registered assets. They express engineering meaning and must not be inferred solely from folder structure or wording.

| Relationship | Direction | Meaning | Normal control |
|---|---|---|---|
| Depends On | Source to prerequisite | Source requires target for correctness, use, release, or support. | Target must exist and satisfy version constraints. |
| Implements | Implementation to intent | Implementation claims to realize a requirement, specification, standard, or architecture. | Conformance evidence is required for release claims. |
| Reviews | Review to reviewed asset | Review examines a named asset version. | Review state and findings are recorded on the review asset. |
| Supersedes | Successor to predecessor | Successor is the preferred authority for the same or expanded purpose. | Predecessor retains history and points forward. |
| Extends | Extension to base | Source adds scope without replacing the base authority. | Compatibility boundary is explicit. |
| Derived From | Derived asset to source | Source content, requirement, evidence, or decision materially informed the derived asset. | Provenance and transformation are recorded. |
| Referenced By | Inverse navigation edge | Target is cited or used by the source. | Maintained as a view of forward references. |
| Verified By | Evidence or test to target | Test or evidence demonstrates conformity to a target. | Method, result, environment, and version are recorded. |
| Validated By | Evaluation or acceptance to target | Evidence demonstrates fitness for intended use. | Population, criteria, and limitations are recorded. |
| Mitigates | Control to risk or threat | Source reduces a stated risk, threat, or failure mode. | Residual risk and owner are recorded. |
| Released In | Asset to release | Asset is included in a named release or baseline. | Release state and exact version are recorded. |
| Owned By | Asset to accountable role | Role or group is accountable for the asset. | Current person or contact is recorded. |
| Governed By | Asset to authority | A policy, standard, constitution, or authority controls the asset. | Authority and precedence are explicit. |
| Conflicts With | Asset to incompatible asset | Two assets cannot both apply within the stated scope. | Resolution, precedence, or exception is recorded. |
| Replaces | New asset to old asset | New asset takes over an operational or procedural role. | Replacement boundary and effective date are explicit. |
| Supports | Asset to supported capability or release | Asset provides ongoing support for a target. | Support window and obligations are recorded. |
| Illustrates | Example to concept | Example explains or demonstrates a concept. | Example cannot silently change normative authority. |
| Generates | Source to derived artifact | Source produces a controlled output or release artifact. | Generation method, version, and integrity reference are recorded. |

Forward relationships are authoritative. Inverse relationships such as Referenced By are maintained for navigation and impact analysis.

**Graph rules.**

- Every relationship has a source, target, type, and effective version or scope.
- Relationship meaning shall not be overloaded. Use Extends instead of Depends On when the source adds compatible scope.
- Supersedes, Replaces, and Conflicts With require an explicit decision and affected release boundary.
- Implements, Verified By, and Validated By require evidence appropriate to the claim.
- Relationship cycles are prohibited for dependency and supersession graphs unless an ADR documents a deliberate peer protocol or mutual relationship.
- Relationship changes are versioned and reviewable when they affect release, security, architecture, or compliance.
- A relationship to an unregistered target is invalid.

**Rationale.** A typed graph supports impact analysis, release planning, audits, and future tooling without forcing every relationship into a single vague link.

## 18. Repository Navigation Model

The repository shall be navigable through four complementary axes:

1. **Identity axis:** canonical identifier, title, class, subtype, and domain.
2. **Lifecycle axis:** registration status, review state, release state, version, and support window.
3. **Responsibility axis:** author, reviewer, maintainer, architecture owner, release owner, governance authority, and risk owner.
4. **Engineering graph axis:** dependencies, requirements, decisions, implementations, tests, evaluations, releases, and operations.

The preferred human navigation path is:

- Master Index.
- Asset class index.
- Asset detail at the canonical location.
- Related review, dependency, release, and evidence records.
- Historical versions, predecessors, successors, and archived records.

The preferred repository layout is conceptual rather than prescriptive. It should make ownership and discovery obvious while the identifier remains authoritative. A recommended layout is:

- docs
  - governance
  - architecture
  - requirements
  - reviews
  - standards
  - specifications
  - reference
  - adr
  - research
  - roadmap
  - release
  - security
  - operations
  - archive
- implementations
- examples
- evaluations
- tests
- register
- index

A future repository may shard these areas by domain or release branch. Such changes are location changes, not identity changes.

**Navigation requirements.**

- The Master Index is reachable from the repository root.
- Each category index links to the authoritative asset and shows its state.
- Every canonical asset links to its parent index and material related assets.
- Archive navigation remains available even when an asset is no longer active.
- Private or restricted assets have a visible placeholder record when the existence of the asset is not itself restricted.
- Search and browsing may be implemented by any future tool, but the information architecture must remain readable without that tool.

**Trade-off.** A flat directory is easy at small scale; category and domain views scale better. A multi-level layout can create duplication if treated as authority. The Register and identifiers prevent the layout from becoming a competing identity system.

## 19. Master Index Structure

The Master Index is the authoritative navigation projection of the Asset Register. It shall contain or link to:

- Project and index purpose.
- Register authority, custodian, version, and last verification.
- Current AIOS release and release-line pointers.
- Foundational assets, including AIOS-0000A, AIOS-0001, and AIOS-0002.
- Asset class indexes and controlled vocabulary reference.
- Active assets grouped by class and domain.
- Active reviews and release blockers.
- Planned and future assets.
- Current owners and unowned-asset findings.
- Recent changes and recently superseded assets.
- Health metrics and last quality assessment.
- Open questions, exceptions, and governance decisions.
- Archive navigation and retention statement.

Each Master Index entry should expose at least:

- Asset identifier.
- Title.
- Class and domain.
- Version.
- Review state.
- Release state.
- Maintainer.
- Canonical location.
- Last updated date.
- Links to review, release, successor, and critical dependencies.

The Master Index is a controlled view, not a manually reinterpreted summary. If the Master Index and Register disagree, the Register is authoritative and the discrepancy is a quality defect.

**Update rule.** The Index is updated whenever an asset is registered, materially changed, approved, released, superseded, archived, removed, or moved. The last synchronization point is recorded.

**Scale rule.** At more than several hundred assets, the Master Index should remain a landing page and use class, domain, release, owner, state, and archive views rather than becoming an exhaustive hand-edited list. The architecture allows future generated projections without requiring them.

## 20. Engineering Asset Register Structure

The Engineering Asset Register is the complete inventory and authoritative metadata record. It shall organize each asset record into the following conceptual groups:

| Group | Required content |
|---|---|
| Identity | Identifier, title, class, subtype, domain, aliases, and registration status. |
| Purpose and scope | Purpose summary, scope, exclusions, consumers, and authority boundary. |
| Ownership | Author, reviewer, maintainer, architecture owner, release owner, governance authority, and risk owner. |
| Lifecycle | Review state, release state, version, created date, updated date, effective date, and support window. |
| Location | Repository, branch or release track, canonical path, external source, and access classification. |
| Traceability | Requirements, decisions, parent assets, derived-from information, review records, and released versions. |
| Dependencies | Required and optional dependencies, version boundaries, owners, and validation method. |
| Relationships | Typed forward relationships, successor and predecessor links, conflicts, and support relationships. |
| Quality and risk | Risk classification, findings, exceptions, conformance claims, evidence, and open issues. |
| History | Version changes, state transitions, approvals, location moves, migrations, and retirement decisions. |
| Integrity | Source revision or other verification reference for released or high-risk assets. |

The Register must provide one current record per asset identity and an immutable history of material revisions and state transitions. A historical version is not a competing current record.

Register records shall distinguish:

- Unknown from not applicable.
- Planned from committed.
- Approved from released.
- Current from latest edited.
- Legacy from removed.
- Referenced from depended upon.
- Author from accountable owner.
- Reviewer from approver.
- Exception from acceptance of ordinary conformance.

**Conceptual record example.** A record for AIOS-ADR-CORE-000001 identifies its title, decision scope, author, reviewer, architecture owner, governance authority, version, review state, affected assets, predecessor decisions, release implications, and exact review outcome. It does not duplicate the ADR's full content in the Register.

**Rationale.** Grouping fields by engineering purpose makes the Register understandable to humans and allows future implementations to choose a document, table, or service representation without changing semantics.

## 21. Release Index

The Release Index is the release-focused view of the Register.

For each release or baseline it shall show:

- Release identifier, name, target date, and release owner.
- Included assets and exact asset versions.
- Planned, Current, Future, Legacy, and Removed relationships.
- Release-critical requirements and acceptance evidence.
- Architecture and governance approvals.
- Required implementations, tests, evaluations, security controls, and operational assets.
- Dependency readiness and incompatible or unresolved dependencies.
- Open risks, exceptions, blockers, and risk owners.
- Migration, rollback, compatibility, and support obligations.
- Release notes and post-release follow-up assets.

The Release Index shall distinguish what is part of a release from what merely informed it. A referenced ADR or research asset is not release membership unless the release record says so.

**Release rule.** A release cannot be declared Current when required assets are unregistered, unapproved, unavailable, unresolved, or missing mandatory evidence.

**Rationale.** Release owners need a bounded view of the asset graph, not a repository-wide list that hides release-specific gaps.

## 22. Architecture Index

The Architecture Index groups architecture assets and their decision context.

It shall expose:

- Architecture assets by domain and version.
- Architecture Owners and governance authorities.
- Current, planned, future, legacy, and superseded architecture.
- Architectural boundaries, interfaces, and assumptions.
- Related requirements, standards, ADRs, implementations, reviews, tests, and evaluations.
- Known architectural conflicts and exception decisions.
- Conformance profiles and implementation claims.
- Architecture review status and unresolved findings.
- Affected release lines and compatibility boundaries.

Architecture authority is determined by approved state, scope, effective date, and governance precedence, not by document location or title alone.

**Architecture authority rule.** When two approved architecture assets appear to conflict, the Architecture Index must identify the governing authority, affected scope, and resolution ADR. Until resolved, the conflict is a release and architecture health finding.

## 23. Governance Index

The Governance Index groups assets that establish rules, decision authority, roles, controls, and exceptions.

It shall show:

- Governance assets and their authority levels.
- Effective dates and review cadence.
- Governance authorities and accountable owners.
- Policies, standards, constitutions, frameworks, and operating rules.
- Exceptions, waivers, and their expiration dates.
- Relationships to affected architecture, requirements, security, operations, and releases.
- Public versus restricted applicability.
- Superseded and archived governance history.

Governance assets shall state what they govern, what they do not govern, and the authority used to approve them.

**Precedence rule.** The Governance Index shall make precedence visible where assets overlap. A lower-authority document cannot silently override a higher-authority constitution, governance policy, or approved standard.

**Risk.** Governance drift is likely when policies are copied into operational documents. The index requires each copy or derivative to link to the authoritative governing asset and disclose local deviations.

## 24. ADR Index

The ADR Index is the decision register for consequential technical, product, governance, security, and operational decisions.

Each ADR entry shall expose:

- ADR identifier, title, and decision scope.
- Decision status and version.
- Author, reviewer, architecture owner, and governance authority.
- Context, decision, alternatives, rejected options, and rationale.
- Affected requirements, architecture assets, implementations, tests, releases, and operations.
- Dependencies and conflicts.
- Superseded or superseding decisions.
- Review and approval evidence.
- Consequences, risks, reversibility, and revisit conditions.

An ADR remains historical authority for the decision it records even when a later ADR supersedes it. The later decision must state the boundary at which the previous decision no longer applies.

**ADR rule.** A material architectural or release decision shall be recorded as an ADR before or with approval of the affected asset, unless an emergency exception is documented.

**Rationale.** Decisions are often lost in conversations or pull requests. A dedicated index makes rationale and reversal conditions discoverable for future contributors.

## 25. Requirements Index

The Requirements Index is the authoritative navigation view for statements of need, constraints, acceptance conditions, and compliance obligations.

Each requirement entry shall show:

- Requirement identifier, title, type, and source.
- Business, user, technical, security, privacy, operational, or compliance domain.
- Priority, risk, criticality, and rationale.
- Parent objective, capability, or governing obligation.
- Owner, reviewer, architecture owner, and release owner where relevant.
- Current version, review state, release state, and affected releases.
- Acceptance criteria and verification or validation method.
- Implementing specifications, architecture, implementations, examples, tests, evaluations, and release evidence.
- Conflicting, derived, decomposed, or superseded requirements.
- Open assumptions, exceptions, and unresolved ambiguity.

Requirements shall be uniquely identifiable even when they are grouped in one specification. A heading alone is not a registered requirement unless it is governed as a requirement asset or as a controlled requirement record within a registered specification.

**Coverage rule.** Every release-critical requirement must have an approved implementation or explicit disposition, a verification or validation path, and a release decision.

**Traceability rule.** A requirement may be decomposed into several specifications or implementations, but the relationship and coverage boundary must be explicit. Partial implementation shall not be reported as full coverage.

**Rationale.** Requirements are the anchor for evaluating whether AIOS is building the intended system rather than merely producing documents.

## 26. Review Index

The Review Index is the complete view of formal and release-relevant examinations.

Each review entry shall show:

- Review identifier, title, type, and target asset identifier.
- Target version, branch, release, or baseline.
- Review scope, criteria, method, and evidence.
- Reviewers, review owner, architecture owner, security or privacy owner when relevant.
- Start date, due date, completion date, and review state.
- Findings by severity, affected asset, owner, disposition, and due date.
- Approval, rejection, conditional approval, or exception outcome.
- Follow-up review, remediation, or ADR relationships.
- Independence and conflict-of-interest statement.
- Whether the review is required for release readiness.

Review types may include architecture, requirements, design, security, privacy, implementation, test, evaluation, release, operations, governance, and legal or compliance preparation. The type does not replace the asset class; a review remains a REV asset.

**Review closure rule.** A review is not complete merely because comments exist. It requires a recorded disposition for each material finding and an accountable owner for accepted residual risk or follow-up.

**Independence rule.** For high-risk or release-critical assets, the reviewer shall not be the sole author and shall disclose any material conflict.

**Rationale.** A review index turns quality assurance from an informal conversation into a searchable evidence trail while preserving proportionality for low-risk work.

## 27. Implementation Index

The Implementation Index groups concrete implementations of approved intent.

Each implementation entry shall show:

- Implementation identifier, title, class, and supported domain.
- Implemented requirement, specification, standard, architecture, or ADR.
- Language, framework, provider, model family, runtime, and deployment context where relevant.
- Supported interfaces, capabilities, limitations, and compatibility boundary.
- Repository and source revision.
- Author, maintainer, architecture owner, release owner, and security owner where relevant.
- Review state, release state, supported releases, and support window.
- Conformance profile and evidence status.
- Required dependencies and external services.
- Verification tests, evaluations, operational evidence, and known failure modes.
- Alternatives or sibling implementations for the same intent.
- Provider or vendor assumptions and portability constraints.

Multiple implementations may satisfy one specification. The Index must not imply that one implementation is the only authority unless the specification or release explicitly declares that status.

**Conformance rule.** An implementation may claim compatibility only against a named specification version or conformance profile with evidence. Passing one example does not establish complete conformance unless the profile says so.

**Provider-neutrality rule.** Provider names and model identifiers are attributes of an implementation or release configuration, not part of the canonical asset identity. This allows replacement and comparison without breaking references.

**Rationale.** Separating intent from implementation allows AIOS to support multiple languages, providers, deployment environments, and maturity levels without duplicating requirements.

## 28. Evaluation Index

The Evaluation Index records measured quality, suitability, performance, safety, and comparative evidence.

Each evaluation entry shall show:

- Evaluation identifier, title, target asset and version.
- Evaluation question, hypothesis, or decision to be informed.
- Population, dataset, scenario, workload, or test sample.
- Method, metric definitions, baselines, and acceptance thresholds.
- Environment, provider, model, language, release, and configuration where relevant.
- Results, uncertainty, confidence, limitations, and known threats to validity.
- Author, evaluator, reviewer, and decision owner.
- Review state, release state, and evidence integrity reference.
- Findings, recommendation, and follow-up actions.
- Related requirements, tests, security assessments, ADRs, and releases.

Evaluations shall distinguish measured result from interpretation. A benchmark result is not a general claim outside its population and method.

**Evidence rule.** A release claim based on evaluation must identify the evaluation version, method, data or scenario boundary, and limitations.

**Reproducibility rule.** When sensitive data or private infrastructure cannot be exposed, the record shall state the restriction and provide the strongest permitted reproducibility evidence.

**Rationale.** Evaluation evidence often becomes misleading when context is stripped from the number. The Index preserves decision context and uncertainty.

## 29. Testing Index

The Testing Index groups test specifications, acceptance definitions, test evidence, and verification assets.

Each testing entry shall show:

- Test identifier, title, test type, and target asset or requirement.
- Verification or validation objective.
- Preconditions, environment, configuration, and supported release.
- Test method, expected result, observed result, and pass or fail disposition.
- Coverage boundary and known exclusions.
- Test owner, reviewer, maintainer, and release owner.
- Evidence location and integrity reference.
- Defects, risks, exceptions, and follow-up tests.
- Related requirements, implementations, evaluations, security controls, and release records.

Test types may include unit, integration, system, acceptance, regression, compatibility, performance, resilience, security, privacy, usability, operational readiness, and migration testing. The type is controlled metadata, not an alternative identity scheme.

**Coverage rule.** Coverage means demonstrated relationship between a requirement or risk and relevant tests. A count of test cases alone is not coverage.

**Release rule.** A release must identify mandatory tests, results for the release candidate, unresolved failures, approved waivers, and residual risk.

**Rationale.** Testing is a traceability function as well as an execution function. The Index makes it possible to determine what was actually tested for which version and release.

## 30. Security Index

The Security Index is the authoritative navigation view for security, privacy, misuse, threat, vulnerability, and access-control assets.

Each security entry shall show:

- Security identifier, title, scope, and threat or control domain.
- Affected assets, interfaces, providers, data, users, and releases.
- Threat, vulnerability, abuse case, security requirement, or privacy concern.
- Severity, likelihood, impact, residual risk, and risk owner.
- Control, mitigation, detection, response, and recovery relationship.
- Security or privacy owner, reviewer, maintainer, and release owner.
- Review state, release state, exception status, and expiration date.
- Test, evaluation, incident, evidence, and operational relationships.
- Access classification, provenance, and disclosure constraints.
- Remediation status and successor or closure record.

Security exceptions must have an accountable risk owner, compensating controls where available, expiry or review date, and release impact.

**Security gate.** A release cannot be Current with an unresolved critical security finding unless a formally authorised exception explicitly accepts the risk and defines compensating controls.

**Confidentiality rule.** Restricted evidence may be referenced through a controlled placeholder record. Hiding the content does not remove the requirement to register its existence, owner, disposition, and release impact where disclosure is permitted.

**Rationale.** Security metadata must be discoverable enough for engineering decisions while respecting legitimate access restrictions.

## 31. Operations Index

The Operations Index groups assets needed to deploy, support, monitor, recover, and retire AIOS capabilities.

Each operations entry shall show:

- Operations identifier, title, supported capability, implementation, and release.
- Operational owner, maintainer, support contact, architecture owner, and release owner.
- Deployment, environment, dependency, and compatibility boundary.
- Runbook, monitoring, alerting, incident, continuity, backup, recovery, and migration relationships.
- Service objectives, support window, escalation path, and maintenance policy.
- Operational readiness review and evidence.
- Known failure modes, capacity assumptions, recovery objectives, and residual risks.
- Security, privacy, access, and data-handling obligations.
- Current, legacy, future, or removed release state.

**Operational readiness rule.** A capability cannot be marked Current for an operational release unless its required support, monitoring, failure handling, and recovery assets are registered and owned.

**Support rule.** When an implementation is released without operational support, the Release Index shall state that limitation and the affected users or environments.

**Rationale.** A release is not complete when code or documents exist; it is complete when the accountable operators can understand and support the released system.

## 32. Roadmap Index

The Roadmap Index records intended future work without presenting intention as commitment.

Each roadmap entry shall show:

- Roadmap identifier, objective, outcome, and strategic rationale.
- Scope, exclusions, assumptions, dependencies, and affected assets.
- Stage, horizon, target release, and confidence.
- Owner, architecture owner, release owner, and decision authority.
- Required work packages, requirements, research, evaluations, and ADRs.
- Risks, capacity constraints, unknowns, and decision gates.
- Success measures and conditions for cancellation, deferral, or escalation.
- Relationship to current, future, legacy, and removed assets.

Roadmap state is not a release state. A Future asset may be on a roadmap without being Planned for a committed release.

**Commitment rule.** A roadmap item becomes Planned only when the release owner records a target release and the required dependencies, capacity assumptions, and decision gates are visible.

**Rationale.** Separating aspiration from commitment protects release credibility and helps contributors understand which work is exploratory, intended, or approved.

## 33. Archive Index

The Archive Index preserves historical and retired assets without presenting them as current authority.

Each archive entry shall show:

- Asset identifier, title, class, and last approved version.
- Previous canonical location and archived location.
- Review state and release state at retirement.
- Successor, superseding, replacement, or no-successor decision.
- Reason for archive, deprecation, supersession, or removal.
- Effective date and retirement date.
- Retention period, legal hold, access classification, and retrieval method.
- Last known owner, archive custodian, and responsible governance authority.
- Related releases, incidents, reviews, and migration records.
- Integrity reference for the retained version.

Archive is not deletion. An asset may be removed from active navigation but must remain in the Archive Index when its history, decision rationale, release evidence, or legal or operational relevance matters.

**Archive rule.** A current asset cannot be archived without a replacement, a stated end of authority, or a documented decision that no replacement is required.

**Retrieval rule.** Archived assets shall remain discoverable by identifier and linked from successors or affected releases. Access restrictions may limit content visibility but not the existence of the historical relationship when disclosure is permitted.

**Rationale.** Long-lived engineering projects need to explain not only what is current, but why earlier choices existed and when they stopped applying.

## 34. Quality Assurance

Quality assurance applies to the Register, Master Index, category indexes, and each registered asset.

The minimum quality checks are:

| Check | Question | Failure disposition |
|---|---|---|
| Identity uniqueness | Is every identifier unique and correctly formed? | Block registration or release. |
| Identity immutability | Has an identifier been reused or silently reassigned? | Block and restore history. |
| Metadata completeness | Are mandatory fields present and meaningful? | Return to owner or record approved exception. |
| Classification validity | Are class, subtype, and domain controlled values valid? | Correct before approval. |
| Ownership coverage | Does every active asset have accountable roles? | Assign owner or block release. |
| Location validity | Does the canonical location resolve and contain the claimed asset? | Fix path or register an external reference. |
| Referential integrity | Do required links resolve to registered targets? | Block release for material broken links. |
| Version continuity | Are changes and supersession boundaries traceable? | Reconcile history before approval. |
| State validity | Do review and release transitions satisfy rules? | Reject invalid transition. |
| Dependency integrity | Are required dependencies registered, compatible, and available? | Block release or approve exception. |
| Relationship semantics | Are relationship types used correctly and acyclic where required? | Correct edge or document exception. |
| Release completeness | Does release membership match the release record and evidence? | Block release. |
| Review evidence | Is every required review closed with dispositions? | Return for review closure. |
| Conformance evidence | Are claims limited to demonstrated scope? | Remove or qualify claim. |
| Archive integrity | Are predecessors, successors, retention, and retrieval recorded? | Block retirement. |
| Index synchronization | Do Master and category indexes match the Register? | Rebuild or reconcile views. |
| Access and provenance | Are license, source, and access conditions recorded? | Block publication where material. |

Quality findings shall have severity, owner, due date, disposition, and affected assets. Critical findings block release unless formally accepted through the applicable governance authority.

Quality assurance distinguishes:

- Error: information is incorrect.
- Omission: required information is absent.
- Staleness: information has exceeded its review or support interval.
- Ambiguity: multiple interpretations remain possible.
- Conflict: two authoritative records disagree.
- Exception: a known deviation has been approved and bounded.
- Observation: a non-blocking improvement opportunity.

**Rationale.** A register can become a false source of confidence if its fields are present but stale or contradictory. Quality checks therefore test meaning and consistency, not only presence.

## 35. Repository Health Metrics

Repository health metrics shall be computed from the Register and its evidence, not estimated from file counts alone.

Recommended metrics include:

| Metric | Definition | Interpretation |
|---|---|---|
| Registration coverage | Governed repository assets with valid records divided by identified governed assets. | Measures inventory completeness. |
| Identifier defect rate | Duplicate, malformed, or reused identifiers per review period. | Measures identity control. |
| Unowned active assets | Active assets without a current Maintainer or required owner. | Measures accountability risk. |
| Metadata completeness | Active records with all mandatory fields meaningful. | Measures register quality. |
| Broken required references | Required links that do not resolve. | Measures traceability health. |
| Orphan rate | Assets with no valid inbound or outbound relationship where one is expected. | Measures integration into the engineering graph. |
| Stale metadata rate | Assets beyond their review or update interval without an exception. | Measures maintenance discipline. |
| Review aging | Age of open Under Review assets by risk class. | Shows governance bottlenecks. |
| Critical finding count | Unresolved critical QA, security, or release findings. | Direct release risk signal. |
| Dependency resolution rate | Required dependencies that are registered and compatible. | Measures release predictability. |
| Supersession completeness | Retired or replaced assets with valid successors or retirement reasons. | Measures historical coherence. |
| Index freshness | Time since each view was synchronized with the Register. | Measures navigation reliability. |
| Conformance evidence coverage | Implementation claims with evidence divided by total claims. | Measures credibility of compatibility claims. |
| Release traceability | Release assets linked to requirements, reviews, tests, and release records. | Measures reproducibility. |
| Archive retrieval rate | Archived records that can be located and opened by authorized users. | Measures historical usability. |
| Exception aging | Active exceptions past their review date. | Measures governance debt. |

**Baseline targets for AIOS v0.1 release review:**

- 100 percent of release-included assets registered.
- Zero duplicate or reused identifiers.
- Zero unresolved broken required references.
- Zero release-included assets without a Maintainer and Release Owner.
- Zero unresolved critical release or security findings unless an authorised exception exists.
- 100 percent of release-critical requirements linked to implementation and verification or explicit disposition.
- 100 percent of release dependencies resolved or formally accepted.
- 100 percent synchronization of Master Index and required category indexes at release cut.
- 100 percent of superseded release assets linked to successors or documented retirement decisions.

Advisory thresholds for review age, stale metadata, orphan rate, and exception age shall be established after the first measured baseline. Metrics are decision inputs, not targets to optimize at the expense of truth.

**Risk.** Teams may game a metric by marking fields complete without improving quality. Periodic sample audits and reviewer judgment remain mandatory.

## 36. Release Readiness Rules

An AIOS release may be declared ready only when all applicable conditions below are satisfied or explicitly excepted by the authorised Release Owner and risk authority.

### 36.1 Inventory and identity

- Every included asset is registered.
- Every included asset has one canonical identifier and location.
- No identifier is duplicated, reused, or ambiguous.
- Release membership identifies the exact asset version and branch or baseline.
- Master and category indexes agree with the Register.

### 36.2 Authority and review

- Every included asset has the required review state of Approved.
- Required architecture, governance, security, privacy, operational, and release reviews are complete.
- Findings have dispositions and owners.
- Exceptions have authority, scope, expiry or review date, and residual risk.

### 36.3 Traceability and dependencies

- Requirements, architecture, implementations, tests, evaluations, and release artifacts are linked where applicable.
- Required dependencies are registered, version-compatible, and available.
- External dependencies have provenance, access, license, and owner information.
- Superseded assets do not remain unintentionally authoritative.

### 36.4 Evidence and operations

- Release-critical tests and evaluations have results and limitations.
- Security and privacy controls have evidence appropriate to risk.
- Operational support, monitoring, recovery, migration, and incident relationships exist where required.
- Conformance claims identify the profile, version, evidence, and limitations.
- The release record identifies rollback, compatibility, and post-release follow-up obligations.

### 36.5 Decision and sign-off

- The Release Owner records a release decision.
- The Architecture Owner confirms architectural coherence for the release scope.
- Required governance and risk owners accept applicable residual risk.
- The release state of included assets is Current or Planned as appropriate to the release stage; no Draft or Rejected asset is presented as current authority.
- Release blockers are zero, or every exception is formally visible and accepted.

**Fail-closed rule.** A missing mandatory record, unresolved critical finding, incompatible required dependency, or ambiguous authority blocks readiness by default.

**Rationale.** Release readiness is a property of the asset graph and evidence set, not of a date, branch name, or successful build alone.

## 37. Contributor Workflow

The contributor workflow is designed to be simple at intake and strict at publication.

1. Identify whether the work will influence AIOS decisions, implementation, testing, evaluation, release, operations, or governance.
2. If governed, select the class, subtype, domain, and risk level.
3. Request or reserve the next identifier through the Register process.
4. Create the asset at its canonical location with the minimum metadata.
5. State purpose, scope, exclusions, owner, version, review state, and known relationships.
6. Add links to source requirements, decisions, dependencies, and related assets.
7. Develop the asset in Draft and keep changes attributable.
8. Request review when criteria and evidence are ready.
9. Resolve findings or record authorised exceptions.
10. Update the Register and relevant indexes when the asset is approved, moved, released, superseded, archived, or removed.

Contributor rules:

- Do not create a second document to bypass a rejected or superseded asset.
- Do not reuse an identifier or copy a canonical asset without preserving identity.
- Do not claim Current, Approved, compliant, compatible, secure, or supported status without corresponding evidence and metadata.
- Do not merge a release-critical asset with missing ownership or unresolved identity.
- Do not hide material changes in a title-only edit.
- Do not remove an asset without updating successors, references, release membership, and archive information.
- Keep titles and content readable; the identifier is for control, not a substitute for explanation.

**Review burden.** Low-risk examples and draft references should use a lightweight path. High-risk, release-critical, security-sensitive, and architecture-boundary changes require independent review and evidence.

**Contributor experience.** The Master Index should make it possible to find the right class, required fields, examples, reviewers, and related decisions before a contributor starts authoring.

## 38. Future Scalability

The architecture is intended for thousands of assets and several release lines.

Scalability measures include:

- One global identifier namespace with class and domain partitioning.
- Six-digit serial capacity per class and domain.
- Index projections that can be partitioned by class, domain, owner, release, state, or risk.
- Immutable history rather than manual replacement of old records.
- Explicit branch, baseline, provider, language, and environment attributes.
- External reference records for federated repositories and controlled systems.
- Stable aliases for repository migrations.
- Relationship types suitable for future graph analysis.
- Controlled vocabulary versioning.
- Archive and retention views that prevent active navigation from growing without bound.
- Human-readable records that can later be indexed by tools without changing governance semantics.

**Open-source scalability.** Public contributors need predictable identifiers, visible review state, and understandable ownership. Private or restricted assets may expose metadata through approved placeholders while protecting content.

**Enterprise scalability.** Enterprise deployments require separation of duties, access classifications, legal retention, delegated authority, private repositories, and auditable exceptions. These are additional controls, not a different identity model.

**Multi-provider scalability.** Provider, model, language, framework, and hosting attributes remain implementation or environment metadata. An implementation can be replaced without changing the requirement, specification, ADR, test, or release identity.

**Multi-branch scalability.** A release line records the exact asset version and state applicable to that line. Branch divergence is visible through version and release relationships rather than hidden in path names.

**Extension points.**

- Automated index generation.
- Change-impact analysis.
- Graph-based dependency visualization.
- Policy-as-code validation in a future implementation.
- Signed approvals and provenance.
- Federated registers for large organizations.
- Localized or domain-specific indexes.
- Evidence storage and retention integration.

**Trade-off.** A single global Register is conceptually simpler and more consistent; distributed teams may want local registers. Local views may be added, but any federated design must define global identity, authority, conflict resolution, and synchronization before it is adopted.

## 39. Migration Strategy

Migration shall preserve history and avoid creating a false impression that existing unregistered material was never used.

### Phase 1: Establish authority

- Approve the Register concept and appoint a Register Custodian.
- Confirm controlled classes, domains, identifiers, roles, states, and release terminology.
- Record AIOS-0000A, AIOS-0001, and AIOS-0002 as reserved foundational assets.
- Register the current architecture review as a REV asset rather than allowing its historical filename to collide with AIOS-0001.

### Phase 2: Inventory

- Enumerate repository files, directories, external references, generated artifacts, releases, and evidence.
- Identify governed versus ephemeral material.
- Record source location, current owner, apparent class, current use, and known references.
- Mark uncertainty explicitly rather than assigning a false classification.

### Phase 3: Identity allocation

- Classify each governed asset.
- Allocate typed identifiers without reusing serials.
- Preserve old filenames and identifiers as aliases when required.
- Record duplicates, competing authorities, unowned artifacts, and suspected supersession.

### Phase 4: Register and reconcile

- Create minimum records and assign owners.
- Link assets to requirements, architecture, ADRs, reviews, implementations, tests, evaluations, releases, and operations.
- Resolve or explicitly disposition broken and ambiguous references.
- Identify canonical versions and release lines.
- Reconcile the Master Index and category indexes.

### Phase 5: Structural migration

- Move files into the preferred repository navigation model where useful.
- Update canonical links and retain migration aliases.
- Do not change identity merely to match a new directory.
- Archive obsolete duplicates after successor and retention decisions are recorded.

### Phase 6: Baseline and operate

- Establish the first measured health baseline.
- Apply release readiness rules to the next release.
- Schedule periodic ownership, metadata, dependency, and index audits.
- Review migration exceptions until they are closed or converted into permanent governance decisions.

**Migration risks and controls:**

- **False duplicates:** compare scope, authority, version, and use before merging.
- **Broken history:** retain aliases and redirects until references are reconciled.
- **Incorrect owners:** use team accountability plus named contact and an escalation path.
- **Branch divergence:** register branch and release applicability explicitly.
- **Overclassification:** allow a temporary Unknown subtype only with an owner and due date.
- **Silent authority change:** require a successor or governance decision for changed meaning.

**AIOS v0.1 migration assumption.** Existing documents may not yet follow the typed identifier form. Compatibility aliases are therefore required during migration, but all newly created non-foundational assets shall use the typed form.

## 40. Open Questions

The following questions must be resolved during Release Architecture Review or explicitly accepted as v0.1 constraints:

1. Which governance body has final authority over the Register and its controlled vocabulary?
2. Is the Register itself stored as a human-maintained Markdown document, a set of views, or another representation in v0.1?
3. Which role may allocate identifiers when no Register Custodian is available?
4. Are the reserved foundational identifiers AIOS-0000A, AIOS-0001, and AIOS-0002 permanently reserved or transitional?
5. What exact domains should be controlled for the first AIOS release?
6. What is the required review cadence for each class and risk tier?
7. Which assets require signed approval, cryptographic integrity, or immutable external evidence?
8. What retention periods apply to archived, removed, security, legal, and release assets?
9. How are private or confidential assets represented in a public open-source index?
10. How are conflicts resolved when two release branches have different architecture authorities?
11. Which thresholds should be used for advisory health metrics after the first baseline?
12. What conformance profiles will AIOS define for multiple implementations and providers?
13. How are external repository assets synchronized or revalidated?
14. When does a meaningful change require a successor instead of a new version of the same asset?
15. Which emergency changes require retrospective review, and within what deadline?
16. What is the approved alias and redirect policy during repository migration?
17. How will generated indexes be verified against the authoritative Register when future tooling is introduced?
18. What legal, privacy, security, and data residency constraints affect register metadata?
19. What access model permits contributors to discover ownership without exposing restricted content?
20. Which metrics will be reviewed by the Release Owner, Architecture Owner, and Governance Authority, and at what cadence?

**Decision status.** This document is Draft for Release Architecture Review. No section of this specification grants release authority until the applicable governance roles, conformance rules, and baseline policies are approved.

## Appendix A — RR-001 Controlled Registration Record Set

This appendix records the governed assets covered by Repository Readiness Sprint RR-001. It is a
metadata registration update, not a change to constitutional authority, decision routing, or asset
substantive meaning. For foundational assets whose embedded headers remain unchanged by explicit
scope constraint, the Asset Register is authoritative for registration metadata.

| Identifier | Version | Normative status | Lifecycle state | Owning role | Reviewing role | Records custodian | Approval authority | Dependencies | Traceability |
|---|---:|---|---|---|---|---|---|---|---|
| AIOS-0001 | 0.1.0 | Constitutional source; content frozen for WP-001, not operative until bootstrap transition | Registered / Draft source / Future / Bootstrap not executed | Constitutional Authority | Independent Review Authority | Records and Asset Register Custodian | Technical Steering Committee acting as Constitutional Authority | Operating Charter; Architecture Framework; AIOS-TSC-0001 | WP-001; Constitution §§018, 039; AIOS-GOV-CORE-000003 |
| AIOS-BOOT-0001 | 0.1.0 | Controlled bootstrap evidence; non-normative and non-effective | Registered / Draft / Future / Not effective | Constitutional Authority | Independent Review Authority | Records and Asset Register Custodian | Constitutional Authority after lawful transition; no approval implied before bootstrap | AIOS-0001 §§018, 039; AIOS-GOV-CORE-000003; WP-001, WP-009, WP-011 | G-01–G-04; WP-001; bootstrap evidence and transition conditions |
| AIOS-GOV-CORE-000003 | 0.1.0 | Controlled constitutional baseline evidence; non-normative and non-operative | Registered / Approved / Future / Baseline control only | Constitutional Authority | Independent Review Authority | Records and Asset Register Custodian | Technical Steering Committee acting under Constitutional Authority; baseline control only | AIOS-0001 §§018, 039; CBR-001; Independent Constitutional Review | WP-001; AIOS-0001 §§018, 039; G-01–G-04 |
| AIOS-GOV-CORE-000002 | 0.4.0 | Normative governance-action inventory; non-effective until applicable authority conditions exist | Registered / Draft / Future / Not effective | Constitutional Authority | Independent Review Authority | Records and Asset Register Custodian | Technical Steering Committee for WP-002 baseline control | AIOS-0001; AIOS-0000A; AIOS-0002; AIOS-GOV-CORE-000003 | G-01–G-60; WP-002; AIOS-GOV-CORE-000001 |
| AIOS-GOV-CORE-000001 | 0.8.0 | Derived governance implementation; non-effective until applicable authority conditions exist | Registered / Draft source / Future / Not effective | Constitutional Authority | Independent Review Authority | Records and Asset Register Custodian | Technical Steering Committee for WP-002 baseline control | AIOS-0001; AIOS-0000A; AIOS-0002; AIOS-GOV-CORE-000002 | G-01–G-60; WP-002; WP-009 exercise evidence |
| AIOS-PROGRAM-0001 | 0.1.0 | Controlled programme plan; non-normative and subordinate to approved authority | Registered / In Progress / Future / v0.1.0 not ready | Technical Steering Committee | Independent Review Authority | Records and Asset Register Custodian | Technical Steering Committee | AIOS-TSC-0001; AIOS-GOV-CORE-000003; AIOS-GOV-CORE-000001; AIOS-GOV-CORE-000002; AIOS-0002 | WP-001–WP-011; programme critical path; release evidence |
| AIOS-GOV-CORE-000004 | 0.4.0 | Controlled governance baseline evidence; non-normative and non-release-authorizing | Registered / Ready for non-release baseline / Future / Release confirmation pending | Records and Asset Register Custodian | Independent Review Authority | Records and Asset Register Custodian | Technical Steering Committee for baseline control; not AIOS v0.1.0 release approval | AIOS-GOV-CORE-000003; AIOS-GOV-CORE-000001; AIOS-GOV-CORE-000002; AIOS-PROGRAM-0001; AIOS-0002 | WP-001; WP-002; RR-001; first Git baseline; asset and dependency manifests |

The registration records above do not make any asset effective, activate constitutional governance,
appoint authorities, approve AIOS v0.1.0, or authorize a public release. Registration status, review
state, release state, and effectiveness remain separate lifecycle dimensions.

### Appendix A.1 — Deferred governance action ownership metadata

The following ownership assignments provide downstream accountability for the controlled deferrals
already recorded in AIOS-GOV-CORE-000002. They are metadata assignments only. They do not add actions,
change decision classes, or alter Matrix routing.

| Governance actions | Downstream owning role | Dependency | Exit condition |
|---|---|---|---|
| G-01, G-02, G-03, G-04 | Constitutional Authority; Founding Authority function is limited to the acts defined by Section 018 | AIOS-0001 §§018, 039; AIOS-BOOT-0001; WP-001 and validation evidence | Bootstrap adoption, appointment, transition, validation, and sunset conditions are recorded; no authority is inferred before transition |
| G-06 | Constitutional Authority | AIOS-0001 §§018, 039; existing F-01 controlled deferral | A bounded constitutional interpretation route is approved, registered, and evidence-complete |
| G-19 | Constitutional Authority exercised by the TSC | AIOS-0001 §018; GP-02 emergency boundary | A valid constitutional renewal is recorded, or emergency authority expires automatically |
| G-20 | Constitutional Authority for terminal transition; Records and Asset Register Custodian for evidence | AIOS-0001 §018; GP-02; WP-009 and WP-010 evidence | Terminal expiry, termination, remediation, and any separate M-16 release effect are recorded |
| G-24, G-45 | Independent Review Authority for review-exercise evidence; applicable Primary Decision Authority for substantive disposition | AIOS-0001 §039; WP-009 | Review, finding closure, re-review, and final disposition evidence are recorded |
| G-33 | Conformance Authority | Architecture Framework §10; M-15; WP-007 and WP-009 evidence | Current restoration or revalidation evidence produces a valid conformance disposition |
| G-51 | Technical Steering Committee | TSC Sections 2–6; Operating Charter §24 | A controlled TSC finding-disposition record is complete and registered |
| G-55 | Security Authority for containment; Operations Authority for remediation; Independent Review Authority for post-incident review | Architecture Framework §20; Constitution §033; WP-007, WP-008, WP-009, and WP-010 evidence | Disclosure, containment, remediation, review, and any separate release or risk decisions are recorded |
| G-57 | Records and Asset Register Custodian for record form; original Primary Decision Authority for substantive successor action | Constitution §§018, 039; Architecture Framework §18; WP-005, WP-006, and WP-009 | Controlled addendum or successor record is registered with preserved historical provenance |
| G-60 | Technical Steering Committee, subject to external legal and ownership evidence | TSC §16; Constitution §018; Operating Charter §25 | Lawful name, licence, repository, or conformance-mark ownership disposition is evidenced and recorded |

Where a deferred action has multiple component owners, the ownership is intentionally decomposed by
effect. No component owner may approve another component's substantive decision merely because it
owns execution evidence.

## Validation Statement

This draft has been checked for:

- All 40 requested numbered sections.
- Consistent separation of identifier, version, registration status, review state, and release state.
- Consistent use of the AIOS-CLASS-DOMAIN-SERIAL identifier model for new non-foundational assets.
- Explicit treatment of foundational root identifiers and migration aliases.
- Required ownership roles and state values.
- Dependency and relationship semantics.
- Master Index, Register, release, class, and archive views.
- Open-source and enterprise governance needs.
- Quality, health metrics, release readiness, contribution, scalability, and migration controls.
- Explicit assumptions, constraints, trade-offs, risks, and future extension points.

**Final status:** Draft for Release Architecture Review.
