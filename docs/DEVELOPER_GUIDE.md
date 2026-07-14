# Developer Guide

## Document Information

| Field        | Value                                |
| ------------ | ------------------------------------ |
| Product      | <product_name>                       |
| Version      | v1.0.0                               |
| Audience     | Developers, Architects, Contributors |
| Created      | 2025-09-15                           |
| Last Updated | 2026-06-21                           |

---

# 1. Overview

## Purpose

This AI-powered data classification platform is designed to support the complete machine learning lifecycle for classification use cases.

The platform provides capabilities for:

* Dataset Management
* Model Training
* Model Registry
* Model Validation
* Threshold Optimization
* Model Governance
* Activity Auditing

The objective is to provide a governed workflow for developing, validating, and operationalizing classification models.

---

# 2. Current Platform Capabilities

## Training Studio

Provides:

* Dataset Upload
* Feature Selection
* Model Training
* Model Evaluation
* Model Registration

Supported Models:

* TF-IDF + Logistic Regression
* TF-IDF + Support Vector Machine
* TF-IDF + Random Forest
* TF-IDF + XGBoost
* MiniLM + Logistic Regression

---

## Model Registry

Provides:

* Registered Model Catalog
* Metadata Management
* Model Versioning
* Artifact Management
* Model Search

---

## Validation Studio

Provides:

* External Dataset Validation
* Coverage Analysis
* Risk Analysis
* Threshold Optimization
* Validation History
* Validation Lineage Tracking

---

## Governance

Provides:

* Activity Logging
* Validation Run Tracking
* Threshold Decision Tracking
* Model Lineage

---

# 3. Architecture Overview

## Platform Structure

```text
Platform Studio
│
├── Training Studio
├── Model Registry
├── Validation Studio
│
└── Shared Platform Services
    ├── Domain Models
    ├── Enums
    ├── Utilities
    ├── Configuration
    └── Storage Services
```

---

## Architectural Principles

The platform follows the following principles:

### Separation of Concerns

Responsibilities are separated into:

```text
ui/
core/
services/
domain/
shared/
```

---

### Domain Driven Structure

Business concepts are maintained under:

```text
shared/domain/
├── models/
└── enums/
```

Examples:

```text
ValidationRunModel
ValidationRunTypeEnum
```

---

### Metadata Driven Design

Model behavior, lineage, and deployment configuration are persisted through metadata rather than hardcoded application logic.

---

### Filesystem First Persistence

The current implementation uses filesystem-based persistence to maximize portability and simplify deployment.

---

# 4. Development Environment

## Supported Python Version

Officially Supported:

```text
Python 3.11.x
```

---

## Supported Platforms

### macOS

* Apple Silicon (M1/M2/M3/M4)
* Intel

### Windows

* Windows 10
* Windows 11

### Linux

* Ubuntu 22.04+
* RHEL 9+
* Rocky Linux 9+

---

## Minimum Requirements

```text
Python 3.11
8 GB RAM
2 CPU Cores
2 GB Free Disk
```

---

## Recommended Requirements

```text
Python 3.11
16 GB RAM
SSD Storage
4+ CPU Cores
```

---

# 5. Installation

## Clone Repository

```bash
git clone <repository-url>

cd Data-Lense-Platform
```

---

## Create Virtual Environment

### macOS / Linux

```bash
python3.11 -m venv .venv

source .venv/bin/activate
```

### Windows

```bash
py -3.11 -m venv .venv

.venv\Scripts\activate
```

---

## Upgrade Pip

```bash
python -m pip install --upgrade pip
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Validate the Environment

Before launching this platform, verify that the development environment is correctly configured.

```bash
python scripts/validate_datalense_environment.py
```
The validation performs the following checks:

- Python version
- Installed package versions
- Runtime dependencies
- Required storage directories
- Project bootstrap
- The platform startup readiness

Expected result:

```text
ENVIRONMENT STATUS: PASSED

The platform deployment environment is ready.
```

### Start The platform

```bash
streamlit run apps/platform_studio/app.py
```

---

# 6. Platform Specific Dependencies

## macOS

### OpenMP Runtime

Required for:

```text
TF-IDF + XGBoost
```

Install:

```bash
brew install libomp
```

Verify:

```bash
python -c "from xgboost import XGBClassifier; print('OK')"
```

Expected:

```text
OK
```

---

# 7. Installation Verification

## Verify Streamlit

```bash
streamlit --version
```

---

## Verify Scikit-Learn

```bash
python -c "import sklearn; print('sklearn OK')"
```

---

## Verify XGBoost

```bash
python -c "from xgboost import XGBClassifier; print('xgboost OK')"
```

---

## Verify Sentence Transformers

```bash
python -c "from sentence_transformers import SentenceTransformer; print('sentence-transformers OK')"
```

---

# 8. Storage Architecture

The platform uses filesystem-based storage.

## Storage Structure

```text
storage/
├── datasets/
├── metadata/
├── models/
└── validation_runs/
```

---

## Datasets

Stores uploaded training and validation datasets.

```text
storage/datasets/
```

Examples:

```text
tech_data__v2026-06-21_10-38-32.xlsx
no_tech_data__v2026-06-21_10-38-48.xlsx
```

---

## Metadata

Stores platform metadata.

```text
storage/metadata/
├── activity_log.json
├── datasets.json
├── models.json
└── tags.json
```

### activity_log.json

Stores:

* Training Events
* Validation Events
* Threshold Updates
* Registry Operations

### datasets.json

Stores dataset catalog information.

### models.json

Stores model registry information.

Includes:

* Model Metadata
* Registration Details
* Active Model Tracking

### tags.json

Stores reusable tagging metadata.

---

## Models

Stores registered model artifacts.

```text
storage/models/
```

Each model contains:

### Traditional Models

```text
model_<id>/
├── model.pkl
├── vectorizer.pkl
├── label_encoder.pkl
└── metadata.json
```

Used by:

* Logistic Regression
* SVM
* Random Forest
* XGBoost

---

### Embedding Models

```text
model_<id>/
├── model.pkl
├── label_encoder.pkl
└── metadata.json
```

Used by:

* MiniLM + Logistic Regression

---

### Active Model Tracking

Active models are tracked through:

```text
storage/metadata/models.json
```

No separate deployment directory currently exists.

---

## Validation Runs

Stores validation execution history.

```text
storage/validation_runs/
```

Supported Run Types:

```text
validation
threshold_update
```

Capabilities:

* Validation History
* Threshold History
* Validation Lineage
* Audit Trail

---

# 9. Running The platform

Launch:

```bash
streamlit run apps/platform_studio/app.py
```

Default URL:

```text
http://localhost:8501
```

---

# 10. Backup Strategy

The following folders should be included in backup procedures:

```text
storage/datasets/
storage/metadata/
storage/models/
storage/validation_runs/
```

Recommended Frequency:

| Environment | Frequency |
| ----------- | --------- |
| Development | Daily     |
| Production  | Hourly    |

---

# 11. Monitoring (Future)

Potential integrations:

* Prometheus
* Grafana
* ELK Stack
* OpenTelemetry

---

# 12. Enterprise Deployment Considerations

The platform supports:

* Local Deployment
* Enterprise Network Deployment
* Air-Gapped Deployment
* On-Premise Hosting

Current Persistence:

```text
Filesystem
JSON Metadata
Pickle Artifacts
```

Future Enhancements:

* Database Persistence
* SSO Integration
* RBAC
* API Management
* Model Monitoring

---

# 13. Troubleshooting

## Missing Dependencies

Reinstall:

```bash
pip install -r requirements.txt
```

---

## XGBoost Error

Error:

```text
libxgboost.dylib could not be loaded
libomp.dylib not found
```

Resolution:

```bash
brew install libomp
```

Verify:

```bash
python -c "from xgboost import XGBClassifier; print('OK')"
```

---

## Streamlit Startup Issues

Verify:

```bash
python --version

streamlit --version
```

Expected:

```text
Python 3.11.x
```

---

# 14. Updating This Guide

Whenever a new capability is added:

1. Update Section 2 (Current Platform Capabilities)
2. Update Section 3 (Architecture Overview) if architectural changes occur
3. Update Section 8 (Storage Architecture) if storage changes occur
4. Update Section 12 (Enterprise Deployment Considerations) if deployment behavior changes
5. Update Section 13 (Troubleshooting) for new platform dependencies

This structure is intentionally designed to remain stable as the platform evolves.
