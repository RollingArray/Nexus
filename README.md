# DataLense Platform

Enterprise AI-Powered Data Classification and Model Operations Platform

---

## Overview

DataLense is an enterprise AI platform for metadata classification, model operations, and AI-assisted review workflows.

The platform enables organizations to:

* Manage and curate datasets
* Train and evaluate machine learning models
* Govern model lifecycle and deployments
* Execute runtime predictions
* Measure automation coverage and operational impact
* Support human-in-the-loop review processes

DataLense is designed as a modular AI Operations platform with dedicated studios for dataset management, training, validation, model governance, and prediction execution.

---

## Platform Studios

| Studio                  | Purpose                                         |
| ----------------------- | ----------------------------------------------- |
| Dataset Studio          | Dataset management, profiling, and preparation  |
| Training Studio         | Model training and hyperparameter configuration |
| Model Registry Studio   | Model lifecycle and deployment management       |
| Model Validation Studio | Performance evaluation and threshold tuning     |
| Model Prediction Studio | Runtime prediction and review workflows         |
| Activity Studio         | Operational audit and activity tracking         |

---

## Technology Stack

### Application

* Streamlit
* Python 3.11

### Machine Learning

* Scikit-Learn
* XGBoost
* Sentence Transformers (MiniLM)

### Data Processing

* Pandas
* NumPy

### Visualization

* Plotly

### Storage

* File-based model registry
* Joblib artifact persistence

---

## Quick Start

### Clone Repository

```bash
git clone <repository-url>

cd Data-Lense-Platform
```

### Create Virtual Environment

macOS / Linux

```bash
python3.11 -m venv .venv

source .venv/bin/activate
```

Windows

```bash
py -3.11 -m venv .venv

.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run apps/platform_studio/app.py
```

Application URL:

```text
http://localhost:8501
```

---

## Documentation

Detailed documentation is available under the `docs/` directory.

### Architecture

```text
docs/ARCHITECTURE.md
```

Covers:

* Platform architecture
* Studio architecture
* Application flow
* Component structure
* Design decisions (ADRs)

### Deployment

```text
docs/DEPLOYMENT_GUIDE.md
```

Covers:

* Installation
* Environment setup
* Production deployment
* Docker deployment
* Kubernetes considerations
* Backup and recovery

### User Guide

```text
docs/USER_GUIDE.md
```

Covers:

* Dataset workflows
* Model training
* Validation workflows
* Model deployment
* Prediction execution
* Operational analysis

---

## Repository Structure

```text
Data-Lense-Platform/
│
├── apps/
├── assets/
├── data/
├── deployments/
├── docs/
├── logs/
├── models/
├── shared/
├── requirements.txt
└── README.md
```

---

## Supported Python Version

DataLense officially supports:

```text
Python 3.11.x
```

Python 3.13 is currently not recommended due to compatibility limitations with PyTorch and Sentence Transformers.

---

## Version

```text
v1.0.0
```

---

## Disclaimer

DataLense is intended for enterprise evaluation, review, and AI-assisted decision support workflows.

Predictions should be validated through appropriate governance and review processes before use in business-critical operations.

---

## Copyright

© 2026 Collins Aerospace

All rights reserved.
