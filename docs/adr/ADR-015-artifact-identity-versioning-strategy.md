# ADR-015: Artifact Identity & Versioning Strategy

## Status

Accepted

---

## Context

The platform manages multiple platform artifacts, including datasets,
trained models, validation runs, prediction runs, and future assets.
Historically, each artifact generated identifiers, versions, timestamps,
and filenames independently, resulting in inconsistent conventions across
the platform.

As the platform evolved into a unified AI governance platform, a consistent
artifact identity strategy became necessary to improve traceability,
auditability, interoperability, and long-term maintainability.

---

## Decision

The platform shall standardize artifact identity and version management
using the following principles.

### Artifact Identity

Every platform artifact shall be assigned a globally unique identifier
(UUID).

The UUID represents the permanent identity of the artifact and shall
never change throughout its lifecycle.

Example
- 12da18d0-f98c-48fd-85e5-67fe429b2a54
---

### Artifact Version

Every artifact shall receive an automatically generated version using
the following format:

Example
- 20260628.131051.709043


The version uniquely represents the build instance of the artifact and
is intended for user visibility, artifact comparison, and traceability.

---

### Artifact Timestamp

Every artifact shall persist its creation timestamp in Coordinated
Universal Time (UTC) using the ISO-8601 standard.

Example
- 2026-06-28T13:10:51.709043Z


UTC timestamps shall be used exclusively for persistence and audit
purposes.

---

### Local Time Display

User interfaces shall convert UTC timestamps to the user's local
timezone before presentation.

Timestamp conversion shall be performed exclusively through the shared
platform date/time utilities.

---

### Artifact Naming

User-facing artifact names shall include the generated artifact version.

Examples
Tech Data (v20260628.131051.709043)

TF-IDF + Logistic Regression (v20260628.135351.288300)


---

### Artifact Storage

Physical artifact storage shall derive filenames and directories from
the artifact version.

Example
- tech_data__v20260628_131051_709043.xlsx
- model_lr__v20260628_135351_288300


Filesystem naming shall replace version separators with underscores to
maintain cross-platform compatibility.

---

### Shared Platform Utilities

Artifact creation shall be centralized through reusable platform
utilities.

Responsibilities include:

- Artifact version generation
- UTC timestamp generation
- Display version formatting
- Filename version formatting
- Local timezone conversion

Application components shall not generate timestamps or versions
directly.

---

## Consequences

### Benefits

- Consistent artifact identity across the platform
- Human-readable versioning
- Immutable artifact identifiers
- Enterprise-standard UTC timestamp persistence
- Automatic local timezone rendering
- Simplified artifact comparison
- Improved auditability and traceability
- Centralized version generation logic
- Reduced duplication across platform studios

### Trade-offs

- Existing artifact metadata requires migration.
- UUIDs are less human-readable than timestamp-based identifiers.
- Version generation is standardized through shared platform utilities.

---

## Related ADRs

- ADR-004 File-Based Persistence Architecture
- ADR-005 Model Registry Governance
- ADR-007 Metadata-Driven Asset Management
- ADR-009 Activity Logging Architecture
- ADR-012 Python Runtime Standardization