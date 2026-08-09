# Register

**Purpose:** Canonical location for the Engineering Asset Register and controlled register views.

**Authority:** [AIOS-0002 Engineering Asset Register](AIOS-0002-engineering-asset-register.md)

**Owner:** Records and Asset Register Custodian.

**Contents:** The AIOS-0002 control specification and the provisional repository inventory.

**Relationship:** The Register defines asset identity and governance metadata. The Master Index and
release records consume Register data; they do not override it.

## Current registration state

[Current Repository Inventory](current-inventory.md) records the files present during the hardening
pass and RR-001 metadata registration. It is a controlled Register view, not yet a completed
repository-wide authoritative Register. WP-001 and WP-002 baseline assets are registered; ownership,
typed identifier allocation, relationships, review evidence, and release membership remain open for
other repository assets.

AIOS v0.1.0 Foundations remains **NOT READY**. The inventory must be converted into an approved
record set before the release package can claim complete asset coverage.

## Required conversion checks

- Every governed file and controlled view has one canonical identifier or an explicitly approved alias.
- Every active asset has accountable ownership and a review authority.
- Review state, registration state, and release state are recorded separately.
- Relationships and dependencies resolve to registered targets.
- The Master Index and release manifest agree with the Register.
- The source revision and integrity evidence are recorded after an initial commit exists.
