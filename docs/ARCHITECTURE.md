# DataLense Platform Architecture

## Overview

DataLense is a modular AI Operations Platform for dataset management, model training, model governance, validation, deployment, and runtime prediction.

The platform follows a studio-based architecture where each business capability is implemented as an independent studio while leveraging a shared platform layer for common services, user interface components, configuration, and utilities.

---

# Architecture Decision Records (ADRs)

The authoritative source for architectural decisions is maintained under:

```text
docs/adr/
```

Current ADRs:

```text
ADR-001 Studio-Based Modular Architecture
ADR-002 Layered Application Structure
ADR-003 Shared Platform Services
ADR-004 File-Based Persistence Architecture
ADR-005 Model Registry Governance
ADR-006 Active Deployment Strategy
ADR-007 Metadata-Driven Asset Management
ADR-008 Tagging Framework
ADR-009 Activity Logging Architecture
ADR-010 Dialog Framework
ADR-011 Model Explainability Strategy
ADR-012 Python Runtime Standardization
ADR-013: Semantic Embedding Classification Architecture
ADR-014: Feature Type Abstraction Strategy
ADR-015: Artifact Identity & Versioning
ADR-016: User Session & Identity Management
ADR-017: Artifact Lifecycle Architecture
ADR-018: UTC Time Management Strategy
```

New architectural decisions should be documented as ADRs before implementation whenever practical.

---

# High-Level Architecture

```text
                         DataLense Platform

┌─────────────────────────────────────────────────────┐
│                   Platform Studio                   │
└───────────────────────┬─────────────────────────────┘
                        │
                        ▼

┌─────────────────────────────────────────────────────┐
│                 Business Studios                    │
├─────────────────────────────────────────────────────┤
│ Dataset Studio                                      │
│ Training Studio                                     │
│ Model Registry Studio                               │
│ Model Validation Studio                             │
│ Model Prediction Studio                             │
│ Activity Studio                                     │
└───────────────────────┬─────────────────────────────┘
                        │
                        ▼

┌─────────────────────────────────────────────────────┐
│               Shared Platform Layer                 │
├─────────────────────────────────────────────────────┤
│ Configuration                                       │
│ Shared Services                                     │
│ UI Components                                       │
│ Utilities                                           │
│ Preprocessing                                       │
└───────────────────────┬─────────────────────────────┘
                        │
                        ▼

┌─────────────────────────────────────────────────────┐
│                Persistence Layer                    │
├─────────────────────────────────────────────────────┤
│ Datasets                                            │
│ Models                                              │
│ Metadata Registries                                 │
│ Deployment Artifacts                                │
└─────────────────────────────────────────────────────┘
```

---

# Repository Structure

```text
apps/
├── activity_studio/
├── dataset_studio/
├── model_prediction_studio/
├── model_registry_studio/
├── model_validation_studio/
├── platform_studio/
└── training_studio/

shared/
├── config/
├── preprocessing/
├── services/
├── ui/
└── utils/

storage/
├── datasets/
├── metadata/
└── models/

docs/
├── adr/
├── ARCHITECTURE.md
├── DEPLOYMENT_GUIDE.md
└── USER_GUIDE.md
```

---

# Architectural Principles

## Studio Ownership

Each studio owns a specific business capability and its associated workflows.

## Shared Platform Services

Cross-cutting concerns are implemented once and reused across the platform.

## Metadata-Driven Management

Datasets, models, tags, deployments, and activities are managed through metadata registries.

## Governed Model Lifecycle

Models progress through training, registration, validation, promotion, deployment, and prediction workflows.

## Explainability First

Model selection prioritizes transparency, governance, and stakeholder trust alongside predictive performance.

---

# Related Documentation

User Documentation

```text
docs/USER_GUIDE.md
```

Deployment Documentation

```text
docs/DEPLOYMENT_GUIDE.md
```

Architecture Decisions

```text
docs/adr/
```
