# ADR-010: Dialog Framework

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall use a centralized dialog framework for managing modal interactions across the platform.

Dialog lifecycle, routing, and state management shall be handled through shared platform services rather than individual studios.

---

## Why

* Ensure consistent user experience
* Avoid duplicated dialog logic
* Simplify state management
* Prevent multiple active dialogs
* Establish a reusable platform pattern

---

## Responsibilities

### Dialog Service

* Open dialogs
* Close dialogs
* Manage dialog state
* Store dialog payloads

### Dialog Router

* Resolve active dialogs
* Render dialog content
* Enforce single-dialog behavior

### Studios

* Request dialog actions
* Supply dialog payloads
* Remain independent of dialog lifecycle management

---

## Dialog Architecture

```text id="7cx6me"
User Action
      ↓
Dialog Service
      ↓
Session State
      ↓
Dialog Router
      ↓
Dialog Component
```

---

## Dialog Principles

### Single Active Dialog

Only one dialog may be active at any point in time.

### Centralized Routing

Dialog rendering shall be managed through a shared router.

### Payload-Based State

Dialogs receive context through structured payloads rather than direct component coupling.

### Studio Independence

Studios should not directly manage dialog lifecycle behavior.

---

## Supported Dialog Types

Examples:

```text id="c0x2ig"
Dataset Preview
Dataset Delete Confirmation
Dataset Tag Management

Model Tag Management
Model Promotion Confirmation
```

Additional dialogs should adopt the same framework.

---

## Benefits

* Consistent dialog behavior
* Reduced code duplication
* Simpler state management
* Easier future enhancements
* Improved maintainability

---

## Tradeoffs

* Additional abstraction layer
* Slightly more implementation complexity
* Requires shared dialog governance

---

## Non-Goals

* Multiple simultaneous dialogs
* Studio-specific dialog frameworks
* Direct dialog-to-dialog communication

---

## Related ADRs

* ADR-003 Shared Platform Services
* ADR-008 Tagging Framework
* ADR-009 Activity Logging Architecture
