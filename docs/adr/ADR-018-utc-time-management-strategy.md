# ADR-018: UTC Time Management Strategy

## Status

Accepted

---

## Context

The platform is designed to support multiple users operating from
different geographic locations and time zones.

Artifacts, activities, validation runs, prediction runs, and
governance events require consistent timestamps for auditability,
traceability, and chronological ordering.

Persisting timestamps using local machine time creates ambiguity,
complicates cross-region collaboration, and introduces
inconsistencies during reporting and analysis.

---

## Decision

The platform shall standardize all persisted timestamps using
Coordinated Universal Time (UTC).

UTC shall become the canonical time representation throughout
the platform.

---

### Timestamp Generation

All timestamps shall be generated through the shared platform
date/time utilities.

Application components shall not generate timestamps directly.

Example

```
2026-06-28T13:10:51.709043Z
```

---

### Timestamp Persistence

All persisted timestamps shall use the ISO-8601 standard with
UTC timezone information.

Examples include:

- Artifact creation
- Activity logging
- Validation execution
- Prediction execution
- User creation
- User login

No platform component shall persist local machine time.

---

### User Interface

All user interfaces shall convert UTC timestamps into the user's
local timezone before presentation.

Timestamp formatting shall be centralized within the shared
date/time utilities.

Example

```
Persisted

2026-06-28T13:10:51.709043Z

Displayed

28-Jun-2026 06:40:51 PM
```

---

### Shared Platform Utilities

Time generation and formatting shall be centralized through
shared platform utilities.

Responsibilities include:

- UTC timestamp generation
- Local timezone conversion
- Standard timestamp formatting

Application components shall not implement custom date or time
conversion logic.

---

### Future Platform Components

All future platform capabilities shall adopt the same UTC
strategy.

Examples include:

- Reports
- Scheduled jobs
- Notifications
- Dashboards
- Monitoring
- AI workflow execution

---

## Consequences

### Benefits

- Consistent audit history
- Cross-timezone collaboration
- Chronological ordering
- Enterprise-standard timestamp management
- Simplified reporting
- Centralized formatting logic
- Reduced implementation duplication

### Trade-offs

- UTC timestamps are less intuitive when viewed directly.
- User interfaces are responsible for local timezone rendering.

---

## Related ADRs

- ADR-004 File-Based Persistence Architecture
- ADR-009 Activity Logging Architecture
- ADR-015 Artifact Identity & Versioning Strategy
- ADR-016 User Session & Identity Management
- ADR-017 Artifact Lifecycle Architecture