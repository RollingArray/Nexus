# ADR-017: Artifact Lifecycle Architecture

## Status

Accepted

---

## Context

The platform manages multiple artifact types, including datasets,
trained models, validation runs, prediction runs, and future
platform assets.

Although these artifacts serve different business purposes, they
share a common lifecycle involving creation, persistence,
registration, governance, audit logging, and user interaction.

Maintaining independent lifecycle implementations for every
artifact introduces duplication, inconsistent governance, and
increased maintenance effort.

---

## Decision

The platform shall adopt a unified artifact lifecycle architecture
for all managed platform assets.

Every artifact shall progress through a standardized lifecycle
regardless of artifact type.

---

### Artifact Lifecycle

```
Create
    │
    ▼
Generate Identity
    │
    ▼
Generate Version
    │
    ▼
Persist Artifact
    │
    ▼
Register Metadata
    │
    ▼
Log Activity
    │
    ▼
Manage Lifecycle
```

---

### Artifact Creation

Every artifact shall be created using shared platform utilities.

Creation responsibilities include:

- Generate UUID
- Generate artifact version
- Generate UTC timestamp
- Build metadata
- Persist artifact

Application components shall not independently generate artifact
identity or version information.

---

### Artifact Registration

Every persisted artifact shall maintain metadata describing:

- Identity
- Version
- Creation timestamp
- Display name
- Physical location
- Status
- Tags

Metadata shall become the authoritative source for artifact
management.

---

### Activity Logging

Artifact lifecycle events shall automatically generate activity
records.

Typical lifecycle events include:

- Created
- Updated
- Promoted
- Activated
- Deleted
- Tagged

Activity logging shall occur immediately after successful
completion of the corresponding lifecycle event.

---

### Artifact Discovery

Platform components shall locate artifacts using metadata rather
than physical storage.

Consumers shall retrieve artifacts through repositories or
platform services instead of directly traversing filesystem
structures.

---

### Artifact Governance

Governance operations shall be metadata-driven.

Examples include:

- Tag management
- Model promotion
- Deployment
- Validation
- Search
- Reporting

No governance workflow shall depend on physical filenames or
directory structures.

---

### Future Artifact Types

All future platform artifact types shall adopt the same lifecycle.

Examples include:

- Prompt Templates
- Feature Stores
- Knowledge Assets
- AI Agents
- Evaluation Reports
- Synthetic Datasets

No alternative lifecycle shall be introduced without explicit
architectural review.

---

## Consequences

### Benefits

- Consistent platform behavior
- Reduced implementation duplication
- Simplified governance
- Improved traceability
- Centralized lifecycle management
- Easier onboarding of future artifact types
- Uniform audit model

### Trade-offs

- All artifact implementations must conform to the shared
  lifecycle.
- Future extensions should build upon the existing lifecycle
  rather than introducing specialized workflows.

---

## Related ADRs

- ADR-003 Shared Platform Services
- ADR-004 File-Based Persistence Architecture
- ADR-005 Model Registry Governance
- ADR-007 Metadata-Driven Asset Management
- ADR-009 Activity Logging Architecture
- ADR-015 Artifact Identity & Versioning Strategy
- ADR-016 User Session & Identity Management