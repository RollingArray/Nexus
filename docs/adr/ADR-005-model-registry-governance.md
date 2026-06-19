# ADR-005: Model Registry Governance

## Status

Accepted

## Author

Ranjoy Sen

## Author

Ranjoy Sen

---

## Decision

All trained models shall be registered before becoming eligible for deployment.

Model registration acts as the governance boundary between model development and production deployment.

---

## Why

* Establish model lifecycle governance
* Enable model version tracking
* Separate training from deployment
* Support auditability and traceability
* Provide controlled promotion workflows

---

## Responsibilities

### Training Studio

* Train models
* Evaluate performance
* Generate model artifacts
* Register trained models

### Model Registry Studio

* Manage registered models
* Compare model versions
* Maintain deployment readiness status
* Manage model metadata

### Registry Service

* Load registry metadata
* Maintain model inventory
* Manage active model assignments
* Support promotion workflows

---

## Model Lifecycle

```text id="2pk27o"
Dataset
   ↓
Training
   ↓
Model Registration
   ↓
Model Review
   ↓
Promotion
   ↓
Deployment
```

---

## Registry Metadata

Each registered model shall maintain:

* Model identifier
* Training timestamp
* Pipeline information
* Evaluation metrics
* Deployment status
* Tags
* Artifact location

---

## Promotion Principles

### Registered Models

A model may exist in the registry without being deployed.

### Active Model

Only approved models may be promoted.

### Deployment Independence

Training completion does not imply deployment approval.

---

## Benefits

* Controlled deployment process
* Improved model governance
* Historical model tracking
* Easier rollback capability
* Better auditability

---

## Tradeoffs

* Additional lifecycle step
* Increased metadata management
* More operational controls

---

## Non-Goals

* Automatic deployment after training
* Direct deployment from Training Studio
* Multiple deployment workflows without registration

---

## Related ADRs

* ADR-004 File-Based Persistence Architecture
* ADR-006 Active Deployment Strategy
* ADR-007 Metadata-Driven Asset Management
* ADR-011 Model Explainability Strategy
