# ADR-003: Shared Platform Services

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

Cross-cutting platform capabilities shall be implemented within the shared layer and reused across studios.

Shared services provide common functionality that is not owned by any individual studio.

---

## Why

* Avoid duplicated implementations
* Promote consistency across studios
* Simplify maintenance
* Enable platform-wide capabilities
* Establish reusable architectural building blocks

---

## Responsibilities

### shared/config/

* Platform constants
* Storage paths
* Application metadata
* Bootstrap configuration

### shared/services/

* Activity logging
* Dialog management
* Tag management
* Shared business services

### shared/preprocessing/

* Data validation
* Shared preprocessing utilities

### shared/utils/

* Serialization utilities
* Date and time utilities
* General helper functions

### shared/ui/

* Common UI components
* Shared visual patterns
* Platform-wide user experience standards

---

## Shared Service Principles

Shared capabilities should be placed under the shared layer when:

* Multiple studios require the capability
* The capability is platform-wide
* Ownership does not belong to a single studio

Examples:

```text
Activity Logging
Dialog Management
Tag Management
Configuration
UI Components
```

---

## Benefits

* Reduced code duplication
* Consistent behavior across studios
* Centralized maintenance
* Faster feature development
* Improved architectural consistency

---

## Tradeoffs

* Shared services require stronger governance
* Poor design can introduce unnecessary coupling
* Changes may impact multiple studios

---

## Non-Goals

* Moving studio-specific logic into shared
* Creating a generic utility layer without ownership
* Allowing studios to bypass shared platform standards

---

## Related ADRs

* ADR-001 Studio-Based Modular Architecture
* ADR-002 Layered Application Structure
* ADR-008 Tagging Framework
* ADR-009 Activity Logging Architecture
* ADR-010 Dialog Framework
