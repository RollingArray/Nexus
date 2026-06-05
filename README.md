# DataLense Platform

Enterprise AI-Powered Data Classification and Model Operations Platform

---

## Overview

DataLense is an enterprise AI platform designed to accelerate metadata classification, data discovery, and operational review workflows using machine learning.

The platform enables organizations to:

- Build and train classification models
- Validate model performance
- Manage model lifecycle and deployments
- Execute runtime predictions on enterprise datasets
- Measure automation coverage and operational savings
- Govern review workflows through configurable thresholds

DataLense was designed as a modular AI operations platform and provides dedicated studios for dataset management, training, validation, model registry management, and runtime prediction.

---

## Key Features

### Dataset Studio

Manage and prepare datasets used for model development.

Features:

- Dataset upload
- Dataset preview
- Dataset profiling
- Training dataset preparation
- Metadata inspection

---

### Training Studio

Train AI classification models using curated datasets.

Features:

- TF-IDF feature generation
- Model training
- Hyperparameter configuration
- Training metrics
- Model artifact generation

---

### Model Registry Studio

Centralized model lifecycle management.

Features:

- Model registration
- Version tracking
- Deployment promotion
- Active model management
- Artifact storage

---

### Model Validation Studio

Evaluate model performance before deployment.

Features:

- Validation dataset execution
- Threshold tuning
- Precision analysis
- Recall analysis
- Confidence distribution analysis

---

### Model Prediction Studio

Execute runtime predictions using deployed models.

Features:

- Batch prediction execution
- Multi-file upload
- Threshold-based classification
- Review queue generation
- Prediction exports
- Confidence analytics
- Automation coverage analysis
- ROI simulation
- Operational savings forecasting

---

## Platform Architecture

```text
┌─────────────────────────┐
│ Dataset Studio          │
└─────────────┬───────────┘
              │
              ▼
┌─────────────────────────┐
│ Training Studio         │
└─────────────┬───────────┘
              │
              ▼
┌─────────────────────────┐
│ Model Registry Studio   │
└─────────────┬───────────┘
              │
              ▼
┌─────────────────────────┐
│ Validation Studio       │
└─────────────┬───────────┘
              │
              ▼
┌─────────────────────────┐
│ Prediction Studio       │
└─────────────────────────┘
```

---

## Repository Structure

```text
Data-Lense-Platform/
│
├── apps/
│   │
│   ├── dataset_studio/
│   ├── training_studio/
│   ├── model_registry_studio/
│   ├── model_validation_studio/
│   ├── model_prediction_studio/
│   └── platform_studio/
│
├── assets/
│   │
│   ├── icons/
│   └── logos/
│
├── models/
│
├── shared/
│   │
│   ├── config/
│   ├── ui/
│   ├── utilities/
│   └── services/
│
├── deployments/
│
├── data/
│
├── logs/
│
├── requirements.txt
│
└── README.md
```

---

## Technology Stack

### Frontend

- Streamlit

### Machine Learning

- Scikit-Learn
- NumPy
- Pandas

### Visualization

- Plotly

### Storage

- File-based model registry
- Artifact management

### Serialization

- Joblib

---

## Installation

### Prerequisites

- Python 3.10+
- pip

---

### Clone Repository

```bash
git clone <repository-url>

cd Data-Lense-Platform
```

---

### Create Virtual Environment

macOS/Linux

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Required Dependencies

Example:

```text
streamlit
pandas
numpy
scikit-learn
joblib
plotly
openpyxl
xlsxwriter
```

---

## Running the Application

From repository root:

```bash
streamlit run apps/platform_studio/app.py
```

Application will be available at:

```text
http://localhost:8501
```

---

## Model Lifecycle Workflow

### Step 1

Upload and prepare datasets.

↓

### Step 2

Train classification models.

↓

### Step 3

Register trained models.

↓

### Step 4

Validate model performance.

↓

### Step 5

Deploy approved models.

↓

### Step 6

Execute runtime predictions.

↓

### Step 7

Measure automation and operational impact.

---

## Prediction Workflow

### Input

Supported formats:

- CSV
- XLSX

Typical content:

- Technical field names
- Business friendly labels
- Metadata descriptions
- Data dictionaries
- Enterprise schema inventories

---

### Runtime Prediction

DataLense:

1. Combines selected text columns
2. Generates TF-IDF features
3. Applies deployed classification model
4. Calculates confidence scores
5. Applies deployment threshold
6. Generates review queue
7. Produces downloadable outputs

---

### Outputs

Generated outputs include:

- Prediction results
- Confidence scores
- Review queue
- Automation coverage metrics
- ROI simulation
- Operational savings projections

---

## Operational Efficiency Simulation

DataLense includes a built-in operational efficiency simulator.

Simulation parameters:

- SME review time
- SME hourly cost
- Monthly workload volume
- Review queue percentage
- Audit sampling rate
- Labor inflation assumptions

Outputs:

- Monthly savings
- Annual savings
- Five-year savings
- Review reduction percentage
- Operational cost comparison
- Five-year cost trend analysis

---

## Configuration

Shared platform configuration is maintained under:

```text
shared/config/
```

Includes:

- Labels
- Paths
- Icons
- Application metadata
- Navigation configuration
- Studio definitions

---

## Logging

Application logs are stored under:

```text
logs/
```

and include:

- Training activity
- Validation activity
- Prediction activity
- Deployment activity

---

## Versioning

Current Version:

```text
v1.0.0
```

---

## Disclaimer

DataLense is currently provided as a Proof of Concept (PoC).

Predictions generated by the platform should be independently reviewed and validated before use in production or business-critical workflows.

Model outputs are probabilistic and dependent on training data quality, deployment thresholds, and operational assumptions.

---

## Copyright

© 2026 Collins Aerospace

DataLense is an internal AI-powered data classification platform developed for enterprise data operations, metadata intelligence, and machine learning-assisted review workflows.

All rights reserved.