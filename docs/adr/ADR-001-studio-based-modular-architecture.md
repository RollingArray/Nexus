# ADR-001: Studio-Based Modular Architecture

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall organize platform capabilities into independent business-focused studios.

Each studio represents a distinct functional area of the platform and owns its user experience, business logic, and workflows.

---

## Why

* Clear separation of responsibilities
* Independent feature evolution
* Reduced coupling between domains
* Simplified navigation and ownership
* Improved maintainability as the platform grows

---

## Responsibilities

### Dataset Studio

* Dataset onboarding
* Dataset profiling
* Dataset governance
* Dataset lifecycle management

### Training Studio

* Model training
* Hyperparameter configuration
* Model artifact generation
* Training diagnostics

### Model Registry Studio

* Model lifecycle management
* Model version tracking
* Deployment promotion
* Model governance

### Model Validation Studio

* Model evaluation
* Threshold analysis
* Deployment readiness assessment

### Model Prediction Studio

* Runtime inference
* Review queue generation
* Operational impact analysis
* Prediction exports

### Activity Studio

* Activity auditing
* Platform observability
* User activity tracking

### Platform Studio

* Application entry point
* Navigation management
* Studio orchestration

---

## Benefits

* Modular architecture
* Clear ownership boundaries
* Easier maintenance
* Scalable feature growth
* Consistent user experience

---

## Tradeoffs

* Increased module count
* More cross-module coordination
* Shared functionality must be carefully managed

---

## Non-Goals

* Monolithic application architecture
* Shared business logic between studios
* Direct dependencies between unrelated studios

---

## Related ADRs

* ADR-002 Layered Application Structure
* ADR-003 Shared Platform Services
