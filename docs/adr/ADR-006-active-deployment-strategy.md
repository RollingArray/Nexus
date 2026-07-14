# ADR-006: Active Deployment Strategy

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall support exactly one active deployment model at a time.

All runtime prediction workflows shall execute against the currently active model.

---

## Why

* Simplify runtime behavior
* Reduce deployment complexity
* Eliminate model selection ambiguity
* Improve operational supportability
* Enable controlled promotion workflows

---

## Responsibilities

### Model Registry Studio

* Display deployment status
* Promote approved models
* Track active deployment assignments

### Registry Service

* Manage active model state
* Enforce single active model rule
* Record promotion history

### Prediction Studio

* Load active deployment
* Execute inference using active model
* Remain independent of training workflows

---

## Deployment Workflow

```text
Train Model
      ↓
Register Model
      ↓
Review Model
      ↓
Promote Model
      ↓
Active Deployment
      ↓
Runtime Prediction
```

---

## Deployment Rules

### Single Active Model

Only one model may be active at any point in time.

### Promotion

Promoting a model automatically deactivates the previously active model.

### Runtime Consistency

All prediction requests execute against the same active deployment.

### Registry Ownership

Deployment status is managed exclusively through the Model Registry.

---

## Benefits

* Predictable runtime behavior
* Simplified deployment management
* Easier troubleshooting
* Faster rollback capability
* Clear governance process

---

## Tradeoffs

* No parallel production deployments
* No built-in A/B testing
* No active-active deployment strategy

---

## Non-Goals

* Multi-model routing
* Canary deployments
* Shadow deployments
* Traffic splitting
* Experiment management

---

## Related ADRs

* ADR-005 Model Registry Governance
* ADR-007 Metadata-Driven Asset Management
* ADR-009 Activity Logging Architecture
