# ADR-002: Layered Application Structure

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

Each DataLense studio shall follow a layered architecture that separates business logic, user interface, configuration, and machine learning concerns.

Studios may implement only the layers required for their responsibilities, but the overall structure shall remain consistent across the platform.

---

## Why

* Clear separation of concerns
* Consistent development experience
* Reduced code duplication
* Easier onboarding for new contributors
* Improved maintainability and testability

---

## Responsibilities

### core/

* Business logic
* Workflow orchestration
* State management
* Lifecycle management

### ui/

* Screen rendering
* User interaction
* Layout composition

### ui/components/

* Reusable UI components
* Visual building blocks
* Studio-specific widgets

### config/

* Studio configuration
* Catalog definitions
* Studio-specific settings

### models/

* Machine learning pipelines
* Model training logic
* Evaluation logic
* Diagnostics generation

---

## Standard Structure

```text
studio/
├── core/
├── ui/
│   └── components/
├── config/
└── models/
```

Studios may omit layers that are not required.

Example:

```text
activity_studio/
├── core/
└── ui/
```

---

## Benefits

* Predictable project structure
* Faster navigation
* Easier code reviews
* Consistent implementation patterns
* Simplified feature development

---

## Tradeoffs

* Additional folders for smaller features
* Requires discipline to maintain boundaries

---

## Non-Goals

* Feature-based folder organization
* Mixing UI and business logic
* Direct UI access to persistence layers

---

## Related ADRs

* ADR-001 Studio-Based Modular Architecture
* ADR-003 Shared Platform Services
* ADR-004 File-Based Persistence Architecture
