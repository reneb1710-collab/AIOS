# AIOS

> **Engineering discipline for increasingly capable software systems.**

AIOS is an engineering framework for capturing, organizing, reviewing, governing, and evolving engineering knowledge for increasingly capable software systems.

AIOS does not introduce a model, runtime, orchestration engine, or programming language. It defines the engineering structure around those technologies: architecture, governance, review, traceability, release management, and long-term maintenance.

The project exists to preserve engineering understanding as software capability and complexity increase.

---

## Engineering Status

**Current release target:** AIOS v0.1.0 Foundations

**Current status:** Draft — **NOT READY**

AIOS v0.1.0 Foundations has not been approved as the first public architectural baseline. Release authority for this target is delegated to the Technical Steering Committee (TSC).

The current decision is recorded in the [AIOS-REV-0002 Release Readiness Review](docs/reviews/AIOS-REV-0002-release-readiness-assessment.md) and the [AIOS-TSC-0001 Resolution](docs/governance/AIOS-TSC-0001-resolution-rev-0002.md).

This repository is a public engineering draft. Its repository contents are licensed under the [Apache License 2.0](LICENSE), but AIOS v0.1.0 Foundations is not an authorized release. The repository does not currently contain a reference implementation, validation tooling, or conformance system.

---

## Why AIOS Exists

Every engineering discipline reaches a point where intuition alone becomes insufficient.

Mechanical engineering developed design standards. Civil engineering developed building codes. Software engineering developed architecture, testing, version control, configuration management, and continuous integration.

These practices did not emerge because innovation slowed. They emerged because increasing capability and complexity demanded greater engineering discipline.

Modern software systems are following the same trajectory. As systems become more capable, they become more difficult to understand, govern, maintain, review, and evolve over time.

AIOS exists to help engineering teams preserve architectural intent, traceability, evidence, and decision quality throughout that lifecycle.

---

## Who AIOS Is For

AIOS is intended for:

- software engineers;
- systems architects;
- AI engineers;
- technical leads;
- engineering managers;
- researchers; and
- organizations building long-lived software systems.

AIOS becomes more useful as system capability, complexity, number of contributors, and operational lifetime increase. Short-lived prototypes and isolated experiments may not require the full governance model.

---

## Why Use AIOS?

AIOS helps engineering teams:

- preserve architectural intent as systems evolve;
- connect engineering decisions to requirements, implementation, verification, and release;
- document rationale, alternatives, risks, and authority;
- reduce architectural drift across long-lived projects;
- establish repeatable engineering review; and
- accumulate engineering knowledge instead of repeatedly rediscovering it.

AIOS complements existing software engineering practices. It does not replace them.

---

## What AIOS Is

AIOS is an engineering framework for governing the lifecycle of increasingly capable software systems.

Its current foundation covers:

- architecture;
- governance;
- engineering review;
- documentation;
- asset identity and traceability;
- release engineering; and
- preservation of engineering knowledge.

These concerns are separated into documents and controlled relationships so that principles remain stable while implementations evolve independently.

The framework is technology-, vendor-, model-, language-, and implementation-independent.

Future engineering work may include reference architectures, validation tooling, conformance systems, enterprise profiles, SDKs, automation, and reference implementations. Those capabilities are not part of the current v0.1.0 baseline.

---

## What AIOS Is Not

AIOS is not:

- an artificial intelligence model;
- a large language model;
- an AI agent framework;
- an orchestration engine;
- a runtime;
- a programming language;
- a software development framework; or
- a replacement for existing software engineering methodologies.

The current repository contains engineering knowledge rather than production software.

---

## Core Engineering Principles

AIOS is guided by a small set of principles. The complete operating philosophy is defined in the [AIOS-0000 Operating Charter](docs/governance/AIOS-0000-operating-charter.md).

### Preserve engineering understanding

Architecture, documentation, review, governance, and traceability preserve engineering intent throughout a system's lifecycle.

### Evidence before assumption

Decisions should be supported by evidence whenever practical. Assumptions should be explicit, reviewable, and continuously challenged.

### Architecture before implementation

Implementation should follow deliberate architectural reasoning rather than convenience.

### Provenance before narrative

Engineering knowledge should preserve its origin. Decisions should remain traceable to the problems, requirements, and discussions that motivated them.

### Continuous engineering review

Engineering knowledge improves through structured review, practical experience, and accumulated evidence.

---

## Repository Guide

The repository is organized around engineering knowledge rather than software modules.

### Current repository assets

- [Governance](docs/governance/README.md): Charter, Constitution, TSC resolutions, and governance records.
- [Architecture](docs/architecture/README.md): Architecture Framework and repository architecture records.
- [Reviews](docs/reviews/README.md): Architecture and release-readiness assessments.
- [Asset Register](docs/register/README.md): Engineering asset identity and metadata.
- [Master Index](docs/index/README.md): Human navigation views.
- [Reference and supporting documentation](docs/README.md): Requirements, standards, decisions, research, roadmap, operations, and archive families.
- [Release records](releases/README.md): Release-package navigation and readiness records.
- [Templates](templates/README.md), [Examples](examples/README.md), and [Assets](assets/README.md): Reusable structures, illustrative material, and supporting media.

The approved repository layout is defined by the [AIOS-REL-0001 Repository Information Architecture and Release Packaging specification](docs/architecture/AIOS-REL-0001-repository-information-architecture-release-packaging.md).

### Planned future surfaces

Top-level tests, evaluations, implementations, and operations surfaces will be introduced only when governed assets exist for them. The current docs/operations directory is the documentation family for operational records; it is not a released implementation operations surface.

---

## Engineering Lifecycle

AIOS uses a controlled lifecycle for governed engineering artifacts:

**Draft → Review → Revision → Accepted → Released → Deprecated → Archived**

The broader engineering flow connects mission and principles to requirements, architecture, decisions, specifications, implementation or workflow, tests and evaluations, risks and findings, acceptance, release, operations, and future change.

A simplified contributor journey is:

**Problem → Architecture → Governance → Implementation or workflow → Verification → Evidence → Review → Release or revision**

The detailed lifecycle and gate rules are defined in the [AIOS-0000A Architecture Framework](docs/architecture/AIOS-0000A-architecture-framework.md).

---

## Roadmap

The roadmap is directional and is not a commitment. Each release requires its own governed review, acceptance evidence, and release decision.

### AIOS v0.1.0 — Foundations

Establish the engineering baseline, governance model, repository architecture, asset register, review process, and publication foundation.

### AIOS v0.2.0 — Reference Architecture

Publish a bounded reference architecture and supporting engineering patterns.

### AIOS v0.3.0 — Validation Tooling

Introduce validation approaches for traceability, quality, release evidence, and bounded conformance.

### AIOS v0.4.0 — Enterprise Profiles

Define bounded profiles for organizational, security, privacy, operational, and deployment contexts where evidence supports them.

### AIOS v1.0.0 — Stable Engineering Framework

Publish a stable, community-reviewed engineering framework with defined maintenance and compatibility expectations.

---

## Getting Started

If you are new to AIOS, read in this order:

1. [Operating Charter](docs/governance/AIOS-0000-operating-charter.md)
2. [Constitution](docs/governance/AIOS-0001-constitution.md)
3. [Architecture Framework](docs/architecture/AIOS-0000A-architecture-framework.md)
4. [Engineering Asset Register](docs/register/AIOS-0002-engineering-asset-register.md)
5. [Release Readiness Review](docs/reviews/AIOS-REV-0002-release-readiness-assessment.md)
6. [TSC Resolution](docs/governance/AIOS-TSC-0001-resolution-rev-0002.md)

Readers interested in project intent may stop after the Operating Charter. Readers studying the engineering system should continue through the Architecture Framework and Asset Register.

---

## Contributing

Public collaboration will begin after the AIOS v0.1.0 Foundations baseline has been approved by the TSC.

Until then, this repository should be treated as a public engineering draft. The current work is focused on architecture, governance, review, traceability, repository construction, and release preparation.

When contribution intake is activated, [CONTRIBUTING.md](CONTRIBUTING.md) will define the contribution route. Contributions are expected to identify their scope, affected assets, owner, risks, evidence, review path, and release impact.

Security concerns must follow [SECURITY.md](SECURITY.md), not public issue or discussion traffic.

---

## Governance Authority

AIOS uses a separated authority model:

| Authority | Responsibility |
| --- | --- |
| [Constitution](docs/governance/AIOS-0001-constitution.md) | Defines stable principles, boundaries, and obligations. |
| [Architecture Framework](docs/architecture/AIOS-0000A-architecture-framework.md) | Defines how AIOS is engineered, reviewed, traced, and evolved. |
| [Independent Reviews](docs/reviews/README.md) | Provide evidence, findings, risks, and recommendations. |
| [Technical Steering Committee](docs/governance/AIOS-TSC-0001-resolution-rev-0002.md) | Makes formal governance decisions and currently holds release authority for v0.1.0 Foundations. |
| [Engineering Asset Register](docs/register/AIOS-0002-engineering-asset-register.md) | Defines asset identity, ownership, relationships, and traceability. |
| Release Authority | Determines whether a named release satisfies its approved criteria. |

The README does not replace these authorities. Significant changes require rationale, trade-offs, evidence, review, and the appropriate formal decision.

---

## Security

The repository is not yet accepting public security reports. Do not disclose sensitive information in public issues or discussions.

The draft security process is described in [SECURITY.md](SECURITY.md). A verified private reporting path must be configured before the first public release.

---

## Support

AIOS does not currently provide a support commitment or service-level guarantee.

Support boundaries and future communication channels are described in [SUPPORT.md](SUPPORT.md). Until public collaboration is activated, the canonical engineering documents remain the primary source of project information.

---

## License

The repository contents are licensed under the [Apache License 2.0](LICENSE). Project attribution is recorded in [NOTICE](NOTICE).

This licensing status does not change the engineering status of AIOS v0.1.0 Foundations, which remains **NOT READY** and is not an authorized release.

## Repository Qualification

This README is an orientation document. It does not resolve open architectural or governance
questions and does not grant release, conformance, or contribution authority.

The current documented scope remains subject to the [Operating Charter](docs/governance/AIOS-0000-operating-charter.md),
[Constitution](docs/governance/AIOS-0001-constitution.md), and Technical Steering Committee decisions.
The [provisional repository inventory](docs/register/current-inventory.md) records the current working
tree while the authoritative Asset Register is being populated.

The architecture and release reviews are historical records of the baselines they examined. Where a
review states that an asset was absent, readers should consult the current inventory and any later
reconciliation record rather than treating the historical observation as a current inventory claim.
