# ADR-008: Tagging Framework

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall provide a centralized tagging framework to support asset organization, discovery, governance, and future search capabilities.

Tags shall be managed as reusable platform metadata and may be applied across multiple asset types.

---

## Why

* Improve asset discoverability
* Enable consistent categorization
* Support governance workflows
* Reduce duplicate classifications
* Prepare for future search and filtering capabilities

---

## Responsibilities

### Tag Registry

* Maintain approved tags
* Prevent duplicate definitions
* Serve as the platform tag catalog

### Dataset Tags

* Categorize datasets
* Improve dataset discovery
* Support dataset governance

### Model Tags

* Categorize models
* Support deployment reviews
* Improve model organization

### Shared Tag Services

* Tag creation
* Tag assignment
* Tag retrieval
* Tag validation

---

## Tag Architecture

```text id="l6uyqe"
Tag Registry
      ↓
Reusable Tags
      ↓
Dataset Tags
      ↓
Model Tags
```

---

## Tag Registry

```text id="mbg8t5"
storage/metadata/tags.json
```

Maintains reusable platform tags.

Examples:

```text id="5y96mb"
Production
Experimental
Validated
Finance
Supply Chain
Technical Data
```

---

## Tagging Principles

### Reusable Metadata

Tags should be reusable across asset types.

### Centralized Ownership

Tag definitions are managed through a single registry.

### Asset Independence

Tags should not be tied to specific datasets or models.

### Extensible Design

Additional asset types may adopt tagging without modifying the framework.

---

## Benefits

* Improved organization
* Better discoverability
* Consistent governance
* Reduced metadata duplication
* Future search readiness

---

## Tradeoffs

* Additional metadata management
* Tag governance required
* Potential tag sprawl if unmanaged

---

## Non-Goals

* Free-form tagging without governance
* Asset-specific tag implementations
* Complex taxonomy management

---

## Related ADRs

* ADR-003 Shared Platform Services
* ADR-007 Metadata-Driven Asset Management
* ADR-009 Activity Logging Architecture
