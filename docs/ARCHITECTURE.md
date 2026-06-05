# DataLense Platform Architecture

## Overview

DataLense is a modular Enterprise AI Operations Platform designed for metadata classification, model lifecycle management, runtime prediction, and operational analytics.

The platform follows a domain-driven modular architecture where each studio owns its business capability while leveraging a shared platform layer for common services, UI components, configuration, and utilities.

---

# Architectural Principles

## Modular by Business Capability

Each studio is independently organized around a business function:

* Dataset Studio
* Training Studio
* Model Registry Studio
* Model Validation Studio
* Model Prediction Studio

This allows capabilities to evolve independently while maintaining a consistent user experience.

---

## Shared Platform Components

Cross-cutting concerns are centralized under the shared layer.

Examples:

* Configuration
* UI Components
* Utilities
* Visualization Components
* File Operations
* Application Metadata
* Styling

---

## Reusable Design System

The platform uses a reusable UI framework built around:

* Page Headers
* Page Footers
* Section Titles
* Navigation Components
* Charts
* KPI Cards
* Operational Dashboards

All studios consume the same design system.

---

# High-Level Architecture

```text
┌──────────────────────────────────────────┐
│              DataLense Platform          │
└────────────────────┬─────────────────────┘
                     │
                     ▼
┌──────────────────────────────────────────┐
│           Platform Navigation            │
└────────────────────┬─────────────────────┘
                     │
     ┌───────────────┼───────────────┐
     ▼               ▼               ▼

 Dataset      Training Studio    Registry Studio
 Studio

     ▼               ▼               ▼

 Validation Studio    Prediction Studio

                     ▼

             Shared Platform Layer
```

---

# Repository Structure

```text
Data-Lense-Platform/

├── apps/
│
│   ├── dataset_studio/
│   ├── training_studio/
│   ├── model_registry_studio/
│   ├── model_validation_studio/
│   ├── model_prediction_studio/
│   └── platform_studio/
│
├── assets/
│
├── deployments/
│
├── models/
│
├── shared/
│
├── data/
│
└── logs/
```

---

# Studio Architecture Pattern

Each studio follows a consistent structure.

```text
studio/

├── core/
├── ui/
│   ├── screens/
│   └── components/
├── services/
└── state/
```

---

# Core Layer

The core layer contains business logic.

Examples:

* Model training
* Prediction execution
* Validation calculations
* ROI calculations

The core layer should never contain UI code.

---

# UI Layer

Responsible for:

* User interaction
* Layout rendering
* Visualization rendering
* Workflow orchestration

UI components remain lightweight and delegate logic to the core layer.

---

# Shared Layer

The shared layer contains reusable platform assets.

```text
shared/

├── config/
├── ui/
├── utilities/
├── services/
```

---

# Model Lifecycle

DataLense implements a complete AI model lifecycle.

```text
Dataset
   │
   ▼
Training
   │
   ▼
Validation
   │
   ▼
Registry
   │
   ▼
Deployment
   │
   ▼
Prediction
```

---

# Prediction Workflow

```text
Dataset Upload
       │
       ▼
Text Preparation
       │
       ▼
Vectorization
       │
       ▼
Prediction
       │
       ▼
Threshold Application
       │
       ▼
Classification
       │
       ▼
Review Queue
       │
       ▼
Operational Analytics
```

---

# Operational Analytics

Prediction Studio includes:

* Automation Coverage
* Review Queue Analysis
* Confidence Distribution
* Threshold Impact Analysis
* ROI Simulation
* Operational Savings Forecasting

---

# Scalability Considerations

Future roadmap:

* Database-backed model registry
* REST APIs
* User authentication
* RBAC
* Audit logging
* Model monitoring
* Active learning
* Human feedback loops
* Cloud deployment

---

# Technology Stack

Frontend

* Streamlit

Machine Learning

* Scikit-Learn
* NumPy
* Pandas

Visualization

* Plotly

Serialization

* Joblib

Data Processing

* Pandas

Deployment

* Streamlit Runtime
