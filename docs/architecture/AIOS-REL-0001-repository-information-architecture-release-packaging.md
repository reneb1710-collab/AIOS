# AIOS-REL-0001 — Repository Information Architecture & Release Packaging

**Document type:** Repository Engineering Specification  
**Document status:** Draft Repository Engineering Specification  
**Target:** AIOS v0.1 Release Engineering  
**Scope:** Repository structure, navigation, community surfaces, and release packaging  
**Architecture status:** Architecture baseline treated as frozen  
**Implementation status:** No implementation, CI/CD, GitHub Actions, or software defined

This specification defines how the AIOS repository should be organized and packaged for its first public GitHub release. It does not redesign AIOS architecture or create technical implementation specifications.

## 1. Repository Philosophy

### Purpose

The repository is the public interface through which contributors, reviewers, maintainers, adopters, and release authorities encounter AIOS.

### Key Principles

The repository shall be:

- Understandable without private context.
- Organized around user intent and asset responsibility.
- Human-readable before tool-dependent.
- Stable under document movement and project growth.
- Explicit about draft, approved, released, legacy, and archived material.
- Small enough to maintain and structured enough to scale.
- Friendly to open-source contributors without weakening governance.
- Reproducible as a release package.
- Free of duplicate authoritative copies.

A directory is an information boundary, not a substitute for an asset identifier. A directory must have one purpose, an accountable owner, a clear maintenance expectation, and a relationship to the Asset Register.

### Top-level directory responsibility catalogue

| Directory | Purpose | Contents | Owner | Maintenance expectations | Relationship to other directories |
|---|---|---|---|---|---|
| .github | Public GitHub community and contribution configuration. | Templates, CODEOWNERS, discussion and project configuration. | Repository Maintainer. | Review configuration at each release; remove stale routes. | Routes work to docs, reviews, templates, releases, and SECURITY.md. |
| docs | Canonical governed documentation root. | Governance, architecture, requirements, reviews, reference, decisions, register, indexes, and archive. | Register Custodian and document-family owners. | Maintain canonical paths, metadata, links, ownership, and index freshness. | Central source for repository knowledge and release references. |
| releases | Public release package records. | Manifests, notes, readiness, support, integrity, and withdrawal records. | Release Authority and Release Manager. | Immutable after publication except controlled addenda or successors. | Collects approved assets and evidence from docs and related directories. |
| templates | Reusable authoring and review structures. | Governance, architecture, requirements, review, release, evidence, and contributor templates. | Framework Custodian. | Version templates with their source rules; remove obsolete forms. | Supports docs, .github, examples, reviews, and releases. |
| examples | Small illustrative and deliberately failing examples. | Contributor, architecture, evidence, release, and failure examples. | Example Owner. | Keep examples scoped, source-linked, and tested for conceptual accuracy. | Demonstrates documents, templates, standards, and release claims. |
| assets | Supporting visuals and non-normative media. | Diagrams, images, accessible renderings, and licensed supporting files. | Asset Owner and Register Custodian. | Record source, license, purpose, accessibility, and orphan status. | Supports docs, examples, reviews, and releases. |
| tests | Governed verification specifications and evidence. | Test plans, acceptance, regression, compatibility, and test evidence. | Test Owner. | Create when governed tests exist; link every test to targets and releases. | Verifies requirements, implementations, controls, and releases. |
| evaluations | Governed validation and comparison evidence. | Evaluation methods, scenarios, metrics, results, and limitations. | Evaluation Owner. | Preserve method, population, uncertainty, and source integrity. | Validates intended use and informs architecture and release decisions. |
| implementations | Concrete implementations of approved intent. | Reference implementations, adapters, libraries, or deployments. | Implementation Maintainer and Architecture Owner. | Create only when scope and conformance boundary are approved. | Implements requirements, specifications, and architecture; supplies evidence. |
| operations | Support and operational readiness assets. | Runbooks, monitoring, recovery, incidents, continuity, and support. | Operations Owner. | Create when a supported implementation or release exists; review on change. | Supports releases and feeds incidents and operational evidence back to docs and reviews. |

### Engineering Rationale

A repository is a product surface. A first-time visitor should not need to infer whether a document is current, authoritative, experimental, or abandoned. Clear structure reduces support load, prevents duplicate work, and improves review quality.

### Related Documents

AIOS-0000 explains the operating philosophy. AIOS-0002 defines asset identity and repository navigation. AIOS-REL-0001 applies those principles to repository engineering.

## 2. Repository Navigation Principles

### Purpose

Navigation principles define how visitors should find information and how maintainers should prevent structural drift.

### Key Principles

1. **Root explains the project.** README, license, status, contribution, and security paths are visible at the repository root.
2. **One canonical location.** Each governed asset has one authoritative location; aliases or redirects preserve history during migration.
3. **Find by purpose.** Visitors navigate by governance, architecture, review, reference, example, release, and contribution intent.
4. **Find by identity.** Asset identifiers remain stable even when directories or titles change.
5. **Browse before search.** Directory names and index pages should be meaningful without specialized tooling.
6. **Use indexes as maps.** The Master Index and category indexes point to the Asset Register and canonical assets; they do not become competing authorities.
7. **Keep current work visible.** Draft, current, future, legacy, superseded, and archived states are explicit.
8. **Avoid empty promise directories.** Future directories are documented as extension points and created when the first governed asset exists.
9. **Optimize the first five minutes.** README to Charter to status to architecture to contribution is the primary path.
10. **Keep releases self-contained.** A release must be understandable from its manifest, notes, included assets, limitations, and evidence.

### Engineering Rationale

Navigation fails when structure reflects the history of the authoring team rather than the questions of repository users. These rules separate discovery from governance and preserve a stable path as AIOS grows.

### Related Documents

AIOS-0002 defines the Master Index, category views, canonical locations, aliases, and asset relationships. AIOS-ARCH-0001 identifies the current absence of a populated Register and release node.

## 3. Top-Level Layout

### Purpose

The top-level layout provides a small number of stable entry points. It is intentionally narrower than the full document taxonomy.

### Key Principles

The recommended v0.1 top-level layout is:

| Top-level directory | v0.1 status | Purpose |
|---|---|---|
| .github | Mandatory | GitHub community configuration, templates, ownership, and discussion guidance. |
| docs | Mandatory | The governed documentation system and all document-family subdirectories. |
| releases | Mandatory | Release manifests, notes, validation records, and package-specific navigation. |
| templates | Recommended | Reusable authoring, review, decision, release, and evidence templates. |
| examples | Recommended when examples exist | Small, explanatory examples that demonstrate approved concepts. |
| assets | Recommended when visual or binary assets exist | Diagrams, images, and other non-normative supporting assets. |
| tests | Future or as needed | Test specifications and evidence when a governed test set exists. |
| evaluations | Future or as needed | Evaluation plans, datasets, methods, and results when governed evaluation exists. |
| implementations | Future or as needed | Concrete implementations after the architecture and conformance boundary are approved. |
| operations | Future or as needed | Operational runbooks, support, monitoring, recovery, and incident assets. |

The following are intentionally not separate v0.1 top-level directories:

- governance
- architecture
- reviews
- reference
- requirements
- standards
- decisions
- research
- roadmap
- register
- index
- archive

These are document families under docs. Keeping them under one documentation root prevents the repository from presenting parallel authority trees.

### Top-level files

| File | v0.1 classification | Engineering rationale |
|---|---|---|
| README.md | Mandatory | First orientation page; routes visitors to Charter, status, architecture, contribution, and releases. |
| LICENSE | Mandatory | Public release cannot establish clear reuse rights without a license. |
| CONTRIBUTING.md | Mandatory | Defines the minimum contribution route and links to detailed templates and governance. |
| SECURITY.md | Mandatory | Provides responsible disclosure and directs security issues away from public issue traffic. |
| CODE_OF_CONDUCT.md | Recommended | Establishes community behavior and escalation expectations. |
| GOVERNANCE.md | Recommended | Short public pointer to governance documents, TSC records, and authority status; must not duplicate the Charter or Constitution. |
| SUPPORT.md | Recommended | States support boundaries and where questions belong; avoids treating GitHub issues as an operational service promise. |
| CHANGELOG.md | Recommended | Provides a human summary of material repository and release changes; detailed release notes remain under releases. |
| CITATION.cff | Recommended | Supports academic discovery and attribution without creating a second project identity. |
| NOTICE | Optional | Used when legal or third-party attribution requires it. |
| AUTHORS.md | Optional | Used only when the project has a deliberate attribution policy; avoid unmanaged personal-data duplication. |
| VERSION | Future | Use only if a release policy requires a machine-readable repository version; the release manifest remains authoritative. |
| SUPPORT_POLICY.md | Future | Introduce when support windows and LTS commitments are formally defined. |

No top-level file may silently become a competing Charter, Constitution, Asset Register, release manifest, or governance authority.

### Engineering Rationale

A small root helps first-time visitors. The complete taxonomy remains available under docs without forcing every document class into the root directory.

### Related Documents

AIOS-0002 defines the asset and index model. AIOS-0000A describes a broader conceptual repository layout; this specification consolidates it into a lower-maintenance public root.

## 4. Documentation Layout

### Purpose

The docs directory is the canonical home for governed written engineering content and its navigation views.

### Key Principles

The recommended docs layout is:

| Directory | Contents | Owner | Maintenance expectations | Relationship |
|---|---|---|---|---|
| docs/governance | Charter, Constitution, governance policies, TSC resolutions, authority records | Governance Authority | Every document states status, authority, owner, and review condition. | Governs architecture, release, contribution, and records. |
| docs/architecture | Architecture Framework, reference architecture, architecture views, boundaries, interfaces | Architecture Authority | Changes require architecture review and traceability. | Consumes Constitution; constrains specifications and implementations. |
| docs/requirements | Bounded requirements and coverage views | Requirements Owner | Every release requirement has source, owner, risk, and verification or validation. | Drives architecture, implementation, tests, and release. |
| docs/standards | Normative technical and process standards | Standard Owners | Standards have scope, applicability, version, review cadence, and supersession. | Constrains specifications and implementations. |
| docs/decisions | ADRs and Framework Decision Records | Decision Owners | Decisions preserve alternatives, rationale, consequences, and reversal conditions. | Explains why architecture and governance changed. |
| docs/reviews | Independent architecture, release, security, privacy, requirements, and operational reviews | Review Authority | Review scope, version, method, findings, dispositions, and dissent are retained. | Provides evidence to owners, TSC, and Release Authority. |
| docs/reference | Glossary annexes, external references, catalogs, and explanatory reference material | Reference Owners | References record provenance, access, observation date, and authority boundary. | Informs work without silently overriding normative documents. |
| docs/research | Research notes, literature reviews, hypotheses, and experiments | Research Owners | Research states uncertainty, method, limitations, and non-production status. | Informs requirements, architecture, evaluation, and roadmap. |
| docs/roadmap | Approved roadmap and planning views | Roadmap Owner | Aspirations are separated from release commitments and current authority. | Guides future work and dependencies. |
| docs/operations | Runbooks, support, recovery, incident, and continuity documents | Operations Owner | Operational assets require a support owner and review cadence. | Supports released implementations and releases. |
| docs/register | Asset Register source and controlled register views | Register Custodian | Identity, metadata, history, and integrity are maintained continuously. | Authoritative for asset identity and governance metadata. |
| docs/index | Master Index and human navigation views | Register Custodian | Views are synchronized with the Register and show freshness. | Routes visitors to canonical assets. |
| docs/archive | Archived, superseded, removed, and retained historical assets | Archive Custodian | Retention, retrieval, successor, reason, and access are recorded. | Preserves engineering memory without presenting old authority as current. |

The existing root-level documents should be moved into these families only after the Register records the move and aliases preserve existing links.

### Engineering Rationale

A single docs root limits navigation sprawl while retaining clear document families. The split between governance, architecture, reviews, register, and index reflects different responsibilities without creating multiple repository authorities.

### Related Documents

AIOS-0002 defines the category index model and canonical location rules. AIOS-0000A defines artifact classes, lifecycle, review, and repository principles.

## 5. Governance Layout

### Purpose

The governance layout makes authority and public decision history discoverable without duplicating governance content.

### Key Principles

Recommended placement:

| Asset type | Recommended location | Contents |
|---|---|---|
| Operating Charter | docs/governance | Purpose, philosophy, operating model, and document orientation. |
| Constitution | docs/governance | Constitutional principles and invariants. |
| Governance policy | docs/governance | Approved authority, community, legal, security, privacy, or operating policies. |
| TSC resolution | docs/governance | Formal decisions, finding dispositions, release conditions, and governance rationale. |
| Governance index | docs/index | View of governance assets sourced from the Register. |
| Governance history | docs/archive | Superseded governance records with preserved authority boundaries. |

The governance directory is not a second Constitution. It is a family location. Each document retains its own authority and lifecycle.

**Owner:** Governance Authority, with the Register Custodian maintaining identity and index metadata.

**Maintenance expectations:** Governance records are reviewed when authority, community, legal, security, release, or dispute conditions change. Historical decisions are not silently overwritten.

**Relationship to other directories:** Governance governs architecture and release processes; it consults reviews and decisions; it is recorded in the Register; it is surfaced by the index; it does not own implementation code or test execution.

### Engineering Rationale

Open-source users need to locate authority and decision history quickly. A dedicated governance family reduces ambiguity while preserving separation between constitutional principles, operating policy, and individual decisions.

### Related Documents

AIOS-0000 provides the Charter. AIOS-0001 provides constitutional content. AIOS-TSC-0001 provides the first formal TSC resolution. AIOS-0000A defines the authority hierarchy that governance must make operational.

## 6. Architecture Layout

### Purpose

The architecture layout provides a clear home for architectural boundaries, process architecture, views, and architecture decisions.

### Key Principles

Recommended placement:

| Asset type | Recommended location | Contents |
|---|---|---|
| Architecture Framework | docs/architecture | How AIOS engineering is performed. |
| Reference architecture | docs/architecture | Approved system boundary, conceptual components, interfaces, and exclusions. |
| Architecture views | docs/architecture | Context, dependency, lifecycle, deployment, trust, and data views. |
| Architecture review | docs/reviews | Independent assessment of architecture, not architecture authority. |
| ADR or FDR | docs/decisions | Decision rationale and consequences. |
| Architecture index | docs/index | Current and historical architecture assets. |

**Owner:** Architecture Authority.

**Maintenance expectations:** Architecture changes require impact analysis, relationship updates, review, and release assessment. Views must identify the source asset and version.

**Relationship to other directories:** Architecture consumes governance and requirements; constrains standards, specifications, implementations, tests, and releases; uses reference material and examples; is challenged by reviews; and is recorded by the Register.

### Engineering Rationale

Architecture becomes hard to maintain when diagrams, decisions, requirements, and reviews are mixed without distinct roles. This layout separates authoritative architecture from evidence and navigation.

### Related Documents

AIOS-0000A is the current Architecture Framework. AIOS-ARCH-0001 identifies its relationship to the Constitution, Register, reviews, and TSC. AIOS-0002 controls architecture asset identity.

## 7. Review Layout

### Purpose

The review layout makes independent challenge visible, version-specific, and distinct from the documents being reviewed.

### Key Principles

Recommended placement:

| Review type | Location | Required content |
|---|---|---|
| Architecture review | docs/reviews | Scope, target version, criteria, findings, risks, disposition, confidence. |
| Release readiness review | docs/reviews | Release target, evidence, blockers, backlog, burndown, recommendation. |
| Security or privacy review | docs/reviews | Scope, threat or privacy boundary, findings, residual risk, disposition. |
| Requirements or traceability review | docs/reviews | Coverage, orphans, ambiguities, owners, and acceptance. |
| Operational readiness review | docs/reviews | Support, monitoring, recovery, incident, and continuity evidence. |
| Review templates | templates/reviews | Reusable review structure, not completed findings. |
| Review index | docs/index | View of review records by target, status, severity, and release. |

**Owner:** Independent Review Authority for content; Register Custodian for identity and index metadata.

**Maintenance expectations:** A review is immutable evidence after closure. Corrections become an addendum or successor review. Findings link to owners and affected asset versions.

**Relationship to other directories:** Reviews consume architecture, requirements, register, implementation, test, evaluation, security, operations, and release evidence. They inform governance and release decisions but do not replace the reviewed assets.

### Engineering Rationale

Mixing review conclusions into the reviewed document hides dissent and complicates history. Separate review records preserve independence and make release evidence auditable.

### Related Documents

AIOS-0001 Architecture Review, AIOS-REV-0002, and AIOS-TSC-0001 establish the current review lineage. AIOS-0000A defines review types, severity, evidence, and gates.

## 8. Reference Layout

### Purpose

The reference layout provides non-normative material that helps users understand and apply AIOS without confusing explanation with authority.

### Key Principles

Recommended placement:

- docs/reference for controlled glossaries, external standards, catalogs, explanatory notes, and reference models.
- docs/research for exploratory material whose claims remain bounded by method and uncertainty.
- reference assets must identify source, provenance, observation date, owner, access conditions, and whether the material is normative.
- A reference may inform a decision but cannot override the Constitution, Framework, approved standard, specification, or release record.
- External content should be registered as an external asset when AIOS relies on it.

**Owner:** Reference Owner or Research Owner, with governance or architecture authority for material normative dependencies.

**Maintenance expectations:** Review links, source validity, licensing, access, and relevance. Mark references stale, superseded, or withdrawn rather than silently changing their meaning.

**Relationship to other directories:** Reference material informs architecture, requirements, reviews, examples, evaluations, and contributor guidance. It is indexed and registered but does not become implementation or release authority by proximity.

### Engineering Rationale

Reference material is essential to research and onboarding, but it creates risk when readers cannot tell whether a statement is a rule, an example, an external claim, or an unresolved hypothesis.

### Related Documents

AIOS-0001 defines truth, evidence, knowledge, and research expectations. AIOS-0002 defines external references, provenance, and relationship types.

## 9. Examples Layout

### Purpose

Examples make AIOS concepts concrete without creating hidden normative behavior.

### Key Principles

Recommended placement:

| Example type | Location | Rule |
|---|---|---|
| Contributor walkthrough | examples/contributor | Demonstrates registration, review, and traceability using clearly marked sample assets. |
| Architecture example | examples/architecture | Demonstrates views or relationships without becoming the reference architecture. |
| Evidence example | examples/evidence | Shows bounded claims, provenance, uncertainty, limitations, and review. |
| Release example | examples/release | Demonstrates a manifest and package map without representing a live release. |
| Failure example | examples/failure | Shows rejected, invalid, unsafe, or incomplete cases and why they fail. |

**Owner:** Example Owner or the owner of the concept being illustrated.

**Maintenance expectations:** Examples are tested for conceptual accuracy and labeled as illustrative, normative, or deliberately failing. They must identify the source asset and version.

**Relationship to other directories:** Examples reference governance, architecture, standards, templates, tests, evaluations, and releases. They do not override those assets and should not be copied into production claims without review.

### Engineering Rationale

Examples are often more influential than prose. Deliberately failing examples are particularly valuable because they show the boundaries of conformance and release readiness.

### Related Documents

AIOS-0000A defines examples and templates as governed artifact types. AIOS-0002 defines the Illustrates and Derived From relationships. AIOS-TSC-0001 requires deliberate failure evidence before broader release confidence.

## 10. Assets Layout

### Purpose

The assets directory stores supporting visual or binary material that is necessary for documentation but is not itself the primary engineering authority.

### Key Principles

Recommended contents:

- Architecture diagrams and source images.
- Accessibility-reviewed screenshots.
- Small supporting media used by examples or documentation.
- Release artwork or badges only when they communicate an approved status.
- Generated renderings when the source asset and generation context are recorded.

Do not store:

- Secrets, credentials, private data, unlicensed third-party material, or uncontrolled generated caches.
- The only copy of a normative decision or requirement.
- Large build outputs that belong in a release package or external artifact store.
- Status badges that imply a release or conformance claim without evidence.

**Owner:** Asset Owner for content; Register Custodian for identity and provenance.

**Maintenance expectations:** Every governed asset records source, license, purpose, accessibility consideration, version, and relationship to the document that uses it. Remove orphaned assets during repository health reviews.

**Relationship to other directories:** Assets support docs, examples, reviews, and releases. They are referenced by canonical documents and should not be treated as a substitute for text.

### Engineering Rationale

Visual material improves comprehension but becomes maintenance debt when it has no source, owner, license, or relationship to the document it represents.

### Related Documents

AIOS-0002 defines provenance, canonical location, integrity, and relationships. AIOS-0000A defines documentation and evidence obligations.

## 11. Template Layout

### Purpose

Templates reduce contributor effort while preserving consistent metadata, review, and release evidence.

### Key Principles

Recommended placement:

| Template family | Location | Primary use |
|---|---|---|
| Governance | templates/governance | Charter, policy, TSC decision, amendment, appeal. |
| Architecture | templates/architecture | Architecture, view, interface, boundary, and ADR structures. |
| Requirements | templates/requirements | Atomic requirement, coverage, acceptance, and traceability. |
| Review | templates/reviews | Review scope, criteria, findings, disposition, and dissent. |
| Release | templates/releases | Release manifest, notes, readiness, support, and withdrawal. |
| Evidence | templates/evidence | Claim, source, method, uncertainty, result, limitation, and integrity. |
| Contributor | templates/contributor | Change proposal, work package, issue, pull request, and discussion guidance. |

**Owner:** Framework Custodian or delegated template owner.

**Maintenance expectations:** Templates are versioned governed assets. Each template names the source standard or framework rules, required fields, and applicability. A template cannot silently add a requirement to an approved specification.

**Relationship to other directories:** Templates support docs, reviews, releases, contributions, examples, and GitHub forms. They are not filled-in authority records until reviewed and registered.

### Engineering Rationale

Templates are useful only when they encode stable expectations. Uncontrolled templates create a shadow process and make the repository appear consistent while meanings diverge.

### Related Documents

AIOS-0000A defines template requirements and artifact classes. AIOS-0002 defines template identity, ownership, version, and relationship metadata.

## 12. Release Layout

### Purpose

The releases directory contains the public release record and the material needed to understand a named repository state.

### Key Principles

Recommended placement:

| Asset | Location | Purpose |
|---|---|---|
| Release manifest | releases/v0.1.0-foundations | Exact asset IDs, versions, paths, states, dependencies, and exclusions. |
| Release notes | releases/v0.1.0-foundations | Human summary, purpose, changes, limitations, and known issues. |
| Readiness record | releases/v0.1.0-foundations | Gate results, review references, risk dispositions, and release decision. |
| Compatibility statement | releases/v0.1.0-foundations | Supported scope, versions, migration, and non-claims. |
| Support statement | releases/v0.1.0-foundations | Support window, maintainer contact, and escalation limits. |
| Integrity record | releases/v0.1.0-foundations | Source revision, package identity, and permitted integrity evidence. |
| Withdrawal or incident record | releases/v0.1.0-foundations | Used only when a release is withdrawn, corrected, or materially affected. |

**Owner:** Release Authority, with Release Manager responsible for package completeness and Register Custodian responsible for identity synchronization.

**Maintenance expectations:** A release directory is immutable after publication except through an addendum, correction, withdrawal, or successor release record. It must not be rewritten to make history appear cleaner.

**Relationship to other directories:** Releases consume governed assets from docs, reviews, tests, evaluations, operations, assets, and examples. They reference GitHub Releases but remain understandable from the repository.

### Engineering Rationale

A release is more than a tag or archive. The release directory provides the evidence and context that make the package reproducible and supportable.

### Related Documents

AIOS-0000A defines baselines and release gates. AIOS-0002 defines the Release Index and release states. AIOS-REV-0002 and AIOS-TSC-0001 define the current blockers and acceptance conditions for v0.1.0.

## 13. GitHub Community Layout

### Purpose

The .github directory provides repository-local community and contribution configuration without becoming a second documentation system.

### Key Principles

Recommended contents:

| Item | v0.1 recommendation | Rationale |
|---|---|---|
| Issue templates | Enable | Route bugs, documentation gaps, governance questions, and feature proposals consistently. |
| Pull request template | Enable | Require scope, asset ID, affected docs, tests or evidence, risks, and release impact. |
| CODEOWNERS | Recommended | Route sensitive governance, architecture, security, and release changes to accountable owners once owners exist. |
| Discussion configuration | Enable selectively | Provide public Q&A and ideas without moving authoritative decisions out of the repository. |
| Project configuration | Enable one bounded project | Track P0 Foundations work and release blockers; avoid duplicating the Asset Register. |
| Label policy | Enable a small controlled set | Make issue and review triage discoverable without creating dozens of unstable labels. |
| Milestones | Enable | Use v0.1 Foundations, v0.2, and focused governance milestones for public visibility. |
| Release configuration | Enable | GitHub Releases should point to the repository release directory and manifest. |
| Wiki | Disable for v0.1 | Prevent a second, weakly controlled documentation authority. Reconsider after maintenance ownership exists. |
| Actions or CI/CD | Not defined here | This specification does not create or authorize automation. |

### Issue policy

Enable Issues for actionable engineering work. Use templates for:

- Documentation or navigation defect.
- Architecture or governance question.
- Asset registration request.
- Release-readiness finding.
- Example or reference improvement.
- Security reports through SECURITY.md rather than public issue disclosure.

Do not use Issues as the authoritative location for architectural decisions. Link an issue to the registered decision, review, or release record.

### Discussions policy

Enable Discussions only with clear categories:

- Q&A for orientation and usage questions.
- Ideas for exploratory proposals that are not yet commitments.
- Announcements for release and governance notices.
- Show and tell for examples and community learning.

Do not use Discussions for security reports, confidential data, final architecture authority, or release approval. Material decisions move into registered documents and review records.

### Projects and milestones

Enable one public project for the v0.1 Foundations release backlog. Its cards should link to registered assets and TSC decisions. Do not recreate the full Asset Register in Projects. Use milestones for release boundaries, not for every document class.

### Labels

Use a small controlled vocabulary such as type, area, priority, lifecycle, security, and release. Label definitions should state ownership and expected use. Do not allow labels to become an ungoverned status system that conflicts with Register states.

**Owner:** Community or repository maintainer, with Governance, Architecture, Security, and Release owners consulted.

**Maintenance expectations:** Review templates, permissions, categories, labels, and links at each release. Remove stale automation or community surfaces rather than leaving them misleadingly active.

**Relationship to other directories:** .github routes work to docs, reviews, templates, releases, and security procedures. It does not hold the canonical content of those areas.

### Engineering Rationale

GitHub features can improve discoverability but can also create multiple sources of truth. AIOS should enable only the features it can moderate, maintain, and connect to the Asset Register and release records.

### Related Documents

AIOS-0000 explains the contributor and governance philosophy. AIOS-0000A defines collaboration and review expectations. AIOS-0002 defines asset identity and contributor workflow. AIOS-TSC-0001 defines the current Foundations backlog.

## 14. Repository Discoverability Strategy

### Purpose

Discoverability ensures that a first-time visitor can understand AIOS and find the next correct document within five minutes.

### Key Principles

The primary path should be:

1. README: one-paragraph explanation, current status, who AIOS is for, non-goals, and links.
2. Status notice: clearly states Draft for TSC Review and v0.1 NOT READY where applicable.
3. Operating Charter: explains purpose, philosophy, scope, and document hierarchy.
4. Quick architecture map: points to Constitution, Framework, Asset Register, reviews, and releases.
5. Contribution path: links CONTRIBUTING, templates, issue forms, discussions, and security.
6. Release path: links the current release directory, manifest, notes, limitations, and support.
7. Master Index: supports deeper asset discovery by identifier, class, state, owner, release, and relationship.

Every major page should provide:

- What this document or directory is for.
- Who owns it.
- Current status and version.
- What to read next.
- What it does not authorize.
- Links to source, review, decision, and release records where relevant.

Search-friendly identifiers, descriptive titles, consistent directory names, and short summaries are required. README content should remain concise; detailed material belongs in governed documents.

**Owner:** Register Custodian for index integrity; repository maintainer for root navigation.

**Maintenance expectations:** Test the five-minute journey at each release with a contributor unfamiliar with the private project context.

**Relationship to other directories:** Discoverability begins at root, travels through docs/index, and links to canonical assets, templates, reviews, examples, and releases.

### Engineering Rationale

A repository is not discoverable merely because search can find files. Visitors need a reliable sequence and visible status, especially when the project contains drafts, reviews, and unresolved decisions.

### Related Documents

AIOS-0000 is the first orientation document. AIOS-0002 defines the Master Index and category views. AIOS-ARCH-0001 identifies the current absence of an operational index and release node.

## 15. Contributor Journey

### Purpose

The contributor journey defines the repository path from first visit to an accepted, traceable change.

### Key Principles

A contributor should be able to:

1. Read README and understand AIOS status, scope, non-goals, and current release posture.
2. Read the Operating Charter before entering detailed architecture or governance.
3. Find the Master Index and determine whether the proposed work already exists.
4. Choose the correct document family, template, and asset class.
5. Request or reserve an identifier without inventing local identity.
6. Record purpose, scope, owner, dependencies, risk, version, and related assets.
7. Use the appropriate issue or pull request template.
8. Receive review routing through CODEOWNERS or documented maintainers.
9. Resolve findings or record an authorized exception.
10. See the final decision, release impact, and next action.

**Owner:** Repository maintainer for the public path; Register Custodian and document owners for the governed work.

**Maintenance expectations:** Run a contributor walkthrough at each release. Track time to first valid contribution, review queue age, broken links, and repeated questions.

**Relationship to other directories:** Starts at root and .github, moves through docs/index and templates, and concludes in docs, reviews, register, and releases.

### Engineering Rationale

The most important contributor experience is predictability. A contributor should not need to know the private history of AIOS to find the correct place, owner, template, and review path.

### Related Documents

AIOS-0000 orients contributors. AIOS-0000A defines work packages, templates, review, and contribution principles. AIOS-0002 defines asset registration and contributor workflow.

## 16. Maintainer Journey

### Purpose

The maintainer journey defines how maintainers keep the repository correct, navigable, and supportable after publication.

### Key Principles

Maintainers should:

- Preserve one canonical location and stable asset identity.
- Keep README, indexes, status, links, owners, and release references current.
- Ensure changes have the right review and release impact.
- Keep examples, templates, assets, and community configuration aligned with approved meaning.
- Watch for stale, orphaned, duplicated, superseded, unowned, or unsupported material.
- Preserve history during moves, renames, deprecation, and archive.
- Transfer ownership before leaving a role.
- Keep the repository honest about its current release, support, and conformance claims.

**Owner:** Repository Maintainer and Register Custodian, with domain maintainers for their asset families.

**Maintenance expectations:** Perform a regular navigation audit, release-cut audit, ownership review, link check, and archive review. Do not optimize for file counts or closed issue counts.

**Relationship to other directories:** Maintainers coordinate root files, .github, docs, templates, examples, assets, releases, and future implementation or operations directories.

### Engineering Rationale

Repository health is a continuous responsibility. A well-designed initial structure will still fail if stale links, orphaned assets, outdated examples, and conflicting status surfaces are allowed to accumulate.

### Related Documents

AIOS-0002 defines repository health metrics, ownership, archive, migration, and contributor workflow. AIOS-0000A defines knowledge evolution and maintenance expectations.

## 17. First-Time Visitor Journey

### Purpose

The first-time visitor journey defines what a public user should understand within five minutes.

### Key Principles

The visitor should follow this sequence:

- **Minute 1:** Read README and see what AIOS is, what it is not, the current status, and why the repository exists.
- **Minute 2:** Read the Operating Charter and understand the philosophy, target users, document hierarchy, and current release boundary.
- **Minute 3:** Open the architecture map and identify the Constitution, Framework, Asset Register, reviews, and TSC decisions.
- **Minute 4:** Open the current release directory or see an explicit notice that no public baseline is yet available.
- **Minute 5:** Find contribution, security, license, support, and discussion paths.

A visitor must not infer that a document is approved merely because it is prominent, recently modified, or linked from an issue.

**Owner:** Repository maintainer, with Register Custodian responsible for navigation views.

**Maintenance expectations:** Validate the journey with someone who has not read the private project history. Record confusing steps as repository issues or documentation changes.

**Relationship to other directories:** Root and .github provide entry; docs and index provide orientation; releases provide package status; templates and examples provide practical next steps.

### Engineering Rationale

Public trust begins with accurate orientation. A clear NOT READY notice is more professional than a polished repository that hides its release status.

### Related Documents

AIOS-0000 is the first document read. AIOS-REV-0002 and AIOS-TSC-0001 provide the current Foundations release posture. AIOS-REL-0001 defines the package that exposes them.

## 18. Documentation Navigation Map

### Purpose

The navigation map gives contributors a direct route from common questions to the correct repository area.

### Key Principles

| Visitor question | First location | Next location | Authority or output |
|---|---|---|---|
| What is AIOS? | README | docs/governance/AIOS-0000 | Operating orientation. |
| What principles govern AIOS? | Charter | docs/governance/AIOS-0001 | Constitution. |
| How is AIOS engineered? | Charter | docs/architecture/AIOS-0000A | Architecture Framework. |
| What assets exist? | docs/index | docs/register | Master Index and Asset Register. |
| What has been reviewed? | docs/reviews | docs/index | Review records and dispositions. |
| Why was a decision made? | docs/decisions | docs/governance | ADR, FDR, or TSC decision. |
| What is in the release? | releases | docs/register and docs/reviews | Manifest, notes, evidence, and status. |
| How do I contribute? | CONTRIBUTING.md | .github and templates | Contribution and review path. |
| How do I report security issues? | SECURITY.md | governance and review process | Protected disclosure path. |
| Where are examples? | examples | docs/reference and templates | Illustrative material and source relationships. |
| Where is operational guidance? | docs/operations | releases | Support and maintenance evidence. |
| What is historical? | docs/archive | docs/index | Superseded, archived, and removed assets. |

The root README should not reproduce the full Charter or Constitution. It should route users to them.

**Owner:** Register Custodian for the map; repository maintainer for root links.

**Maintenance expectations:** Check every route at release cut and when a directory moves. Every route should resolve to a canonical asset or a clear future-status explanation.

**Relationship to other directories:** This map connects all top-level entry points and prevents local directories from becoming isolated knowledge stores.

### Engineering Rationale

Navigation is a relationship problem, not only a folder problem. A stable map preserves discoverability even when the repository grows beyond what a single README can contain.

### Related Documents

AIOS-0002 defines the Master Index and category indexes. AIOS-0000A defines repository structure and derived views.

## 19. Release Packaging Strategy

### Purpose

Release packaging defines how AIOS v0.1.0 Foundations should be presented as a reproducible public repository state.

### Key Principles

The v0.1 release package should be named and described consistently, for example as AIOS v0.1.0 Foundations. The package should contain or point to:

- Release manifest with asset identifiers, versions, canonical paths, states, owners, and dependencies.
- Release notes summarizing purpose, changes, limitations, and known non-goals.
- README and Operating Charter.
- License, contribution, security, support, and community policies.
- Constitution, Architecture Framework, Asset Register, approved architecture content, reviews, and TSC resolution.
- Requirements and traceability evidence required by the release decision.
- Quality, security, privacy, and release-readiness evidence.
- Integrity information for the source revision or package.
- Support window, compatibility boundary, withdrawal, and correction path.
- A clear statement of claims that are not made, including runtime conformance, provider interchangeability, physical actuation, and LTS.

The release directory is the human-readable package index. A GitHub Release should point to it and use the same version, title, notes, and status. The release package must not rely on an external wiki or issue thread for its authoritative contents.

**Owner:** Release Authority and Release Manager, with the Register Custodian maintaining exact asset relationships.

**Maintenance expectations:** Published release records are immutable except through addenda, corrections, withdrawal, or successor releases. Package contents and repository state must be reconciled before publication.

**Relationship to other directories:** Releases collect governed assets from docs, reviews, examples, assets, templates, and future tests or evaluations. .github provides the public release surface but is not the release authority.

### Engineering Rationale

Packaging converts a repository state into a supportable engineering product. It protects users from confusing a moving draft tree with a stable public baseline.

### Related Documents

AIOS-0000A defines baseline and release controls. AIOS-0002 defines release membership and readiness. AIOS-REV-0002 and AIOS-TSC-0001 define current v0.1 conditions.

## 20. Definition of Repository Ready

### Purpose

Repository Ready is the minimum condition for AIOS v0.1 Release Engineering to present a professional public repository and release package.

### Key Principles

The repository is ready only when all applicable conditions below are true.

**Root and legal readiness**

- README, LICENSE, CONTRIBUTING, and SECURITY are present and linked.
- Status and non-conformance are visible.
- Community behavior, support limits, and public contact paths are clear.
- No root file contradicts the authoritative documents.

**Navigation readiness**

- The five-minute visitor journey succeeds.
- The Charter, Constitution, Framework, Register, reviews, TSC decisions, and release directory are discoverable.
- Each document family has one canonical location and a maintained index.
- Moved assets retain stable identifiers and migration aliases.

**Asset and documentation readiness**

- Every release-included asset is registered with identity, owner, version, status, location, and relationships.
- Reviews, decisions, requirements, and release records are linked.
- Draft, approved, current, future, legacy, superseded, archived, and removed states are distinguishable.
- No duplicate authoritative copy exists.

**Community readiness**

- Issue templates, pull request templates, labels, milestones, and discussion categories are configured according to policy.
- Security reports are routed privately.
- Contributors can find the correct template, owner, review path, and appeal path.
- GitHub Wiki is disabled unless a future owner and synchronization policy exist.

**Release readiness**

- The release directory contains a manifest, notes, limitations, support boundary, integrity information, and review references.
- The GitHub Release and repository release directory agree.
- The release package is reproducible from the identified source revision.
- No unapproved or unsupported claim is presented as a release guarantee.

**Future-growth readiness**

- New document families can be added under docs without changing root semantics.
- Future implementation, test, evaluation, and operations directories are created only when governed assets exist.
- Directory ownership and maintenance expectations are recorded.
- Repository metrics include stale links, orphaned assets, unowned assets, index freshness, and release consistency.

**Owner:** Release Authority for the final decision; Repository Maintainer for repository condition; Register Custodian for asset and index evidence.

**Maintenance expectations:** Repository Ready is reassessed for every public release and after material governance, architecture, security, or repository change.

**Relationship to other directories:** Readiness joins root files, .github, docs, templates, examples, assets, releases, and future operational or implementation surfaces into one audited package.

### Engineering Rationale

A repository can be structurally tidy and still not be release-ready. Readiness requires legal clarity, discoverability, asset identity, public process, evidence, release packaging, and maintainability to agree.

### Related Documents

This definition is assessed against the AIOS-0002 Engineering Asset Register, AIOS-REV-0002 Release Readiness Assessment, AIOS-TSC-0001 Resolution, and the release package defined in this specification. The Operating Charter and Architecture Framework provide the project context that the repository must expose, while the Constitution remains the governing source for constitutional authority.

### External senior-engineer test

If a senior engineer from Google, Microsoft, Anthropic, OpenAI, GitHub, or Resend visited the current repository before these changes are implemented, they would immediately understand that AIOS has serious architectural ambition, a document-led governance model, an explicit NOT READY release posture, and a deliberate attempt to separate Constitution, Framework, Asset Register, reviews, and TSC decisions.

They would still see a repository that is not yet professionally maintained because the root README, license, contribution and security surfaces, public navigation, populated Register, release package, owner records, and reproducible v0.1 manifest are absent.

Before AIOS appears professionally maintained, the minimum improvement is to implement this repository structure, publish the root governance files, populate the Register and indexes, move documents into their canonical families with aliases, and produce a release package whose contents and status agree with the TSC decision.

### Final status

**Draft Repository Engineering Specification**  
**Target:** AIOS v0.1 Release Engineering  
**No implementation, CI/CD, GitHub Actions, or commits created.**