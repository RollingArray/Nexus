# ADR-004: File-Based Persistence Architecture

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall use filesystem-based persistence for datasets, model artifacts, metadata registries, and deployment assets.

The platform shall not require a database for core functionality.

---

## Why

* Zero infrastructure dependencies
* Simplified deployment model
* Easy local development
* Portable platform installations
* Straightforward backup and recovery
* Suitable for current platform scale

---

## Responsibilities

### storage/datasets/

* Persist uploaded datasets
* Store source training files
* Store validation datasets

### storage/models/

* Persist trained model artifacts
* Persist feature encoders
* Persist model metadata

### storage/metadata/

* Dataset registry
* Model registry
* Tag registry
* Activity log

### deployments/

* Active deployment assets
* Runtime inference artifacts
* Deployment metadata

---

## Storage Structure

```text id="8w5i91"
storage/
├── datasets/
├── metadata/
│   ├── datasets.json
│   ├── models.json
│   ├── tags.json
│   └── activity_log.json
└── models/
```

---

## Persistence Principles

### Registry Metadata

Stored as:

```text id="r2qibm"
JSON
```

Examples:

```text id="88v5cf"
datasets.json
models.json
tags.json
activity_log.json
```

### Model Artifacts

Stored as:

```text id="tkw9wh"
Joblib / Pickle
```

Examples:

```text id="wy22aj"
model.pkl
vectorizer.pkl
label_encoder.pkl
```

### Datasets

Stored as:

```text id="7q6ewt"
CSV
XLSX
```

---

## Benefits

* Lightweight architecture
* No database administration
* Easy migration between environments
* Simple disaster recovery
* Low operational cost

---

## Tradeoffs

* Limited concurrent access
* No transactional guarantees
* Registry files grow over time
* Not optimized for large-scale workloads

---

## Non-Goals

* Distributed storage
* Database-backed persistence
* Multi-node synchronization
* High-concurrency workloads

---

## Related ADRs

* ADR-001 Studio-Based Modular Architecture
* ADR-003 Shared Platform Services
* ADR-005 Model Registry Governance
* ADR-007 Metadata-Driven Asset Management
