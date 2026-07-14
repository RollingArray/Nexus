# ADR-016: User Session & Identity Management

## Status

Accepted

---

## Context

The platform is a multi-user platform where activities, artifacts,
and governance operations must be associated with the user
performing them.

The platform requires a lightweight identity model that supports
persistent user recognition without introducing a centralized
authentication dependency.

A consistent session management strategy is also required to
restore user context across browser refreshes while maintaining
application simplicity.

---

## Decision

The platform shall implement a lightweight user identity and session
management architecture based on platform-managed user profiles,
browser persistence, and application sessions.

### User Identity

Each platform user shall be assigned a globally unique identifier
(UUID).

Example

```
USR_200450d0-9c86-4251-8274-fbbb893347f5
```

The user identifier shall remain immutable throughout the user's
lifecycle.

---

### User Repository

User information shall be persisted within the platform user
repository.

Each user shall maintain:

- User ID
- Email Address
- Display Name
- Created Timestamp
- Last Login Timestamp

---

### Browser Identity

The current user identifier shall be persisted within browser
local storage.

Key

```
<app_name>.user.id
```

Browser persistence enables automatic restoration of user context
after page refreshes and browser restarts.

---

### Application Session

Each browser session shall establish an application session after
successful user resolution.

Application sessions provide:

- Current user context
- Activity attribution
- Artifact ownership
- Runtime user state

Session information is maintained separately from browser storage.

---

### User Context Resolution

User resolution shall occur using the following order:

1. Active Application Session
2. Browser Local Storage
3. User Repository

If no valid user exists, the platform shall request user
identification.

---

### Activity Attribution

Every platform activity shall record the initiating user.

Examples include:

- Dataset creation
- Model training
- Validation execution
- Model promotion
- Tag management
- Platform administration

---

### Shared Platform Services

User identity management shall be centralized through reusable
platform services.

Responsibilities include:

- User Repository
- User Context Service
- Session Service
- Browser Storage Service

Application components shall not directly manage user identity.

---

## Consequences

### Benefits

- Persistent user experience
- Consistent activity attribution
- Lightweight architecture
- No external authentication dependency
- Centralized identity management
- Improved auditability
- Simplified user context restoration

### Trade-offs

- Browser storage is device-specific.
- User identity is platform-managed.
- Enterprise authentication integration requires future extension.

---

## Related ADRs

- ADR-003 Shared Platform Services
- ADR-009 Activity Logging Architecture
- ADR-015 Artifact Identity & Versioning Strategy