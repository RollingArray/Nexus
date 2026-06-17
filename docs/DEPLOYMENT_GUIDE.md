# DataLense Deployment Guide

## Overview

This guide describes how to deploy DataLense in local, development, and enterprise environments.

---

# Prerequisites

## Supported Python Version

DataLense officially supports:

```text
Python 3.11.x
```

Python 3.13 is currently not recommended due to compatibility limitations with:

* PyTorch
* Sentence Transformers
* Hugging Face Transformers

These libraries are required for current and future NLP model pipelines, including semantic embedding models such as MiniLM.

---

## Minimum Requirements

* Python 3.11
* 8 GB RAM
* 2 CPU Cores
* 2 GB Free Disk Space

---

## Recommended Requirements

* Python 3.11
* 16 GB RAM
* SSD Storage
* 4+ CPU Cores

---

# Installation

## Clone Repository

```bash
git clone <repository-url>

cd Data-Lense-Platform
```

---

## Verify Python Version

```bash
python3.11 --version
```

Expected:

```text
Python 3.11.x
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

## Upgrade pip

```bash
python -m pip install --upgrade pip
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Verify Installation

```bash
streamlit --version
```

Expected:

```text
Streamlit x.x.x
```

---

# Folder Preparation

Ensure the following directories exist:

```text
data/
logs/
models/
deployments/
```

Create them if missing:

```bash
mkdir data logs models deployments
```

---

# Configuration

Shared platform configuration resides under:

```text
shared/config/
```

Key configuration areas include:

* Labels
* Paths
* Application Metadata
* Navigation
* Icons
* Deployment Settings

---

# Launch Application

From the repository root:

```bash
streamlit run apps/platform_studio/app.py
```

---

# Local Access

Default URL:

```text
http://localhost:8501
```

---

# Production Deployment

## Docker

Example Dockerfile:

```dockerfile
FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 8501

CMD ["streamlit", "run", "apps/platform_studio/app.py"]
```

Build:

```bash
docker build -t datalense .
```

Run:

```bash
docker run -p 8501:8501 datalense
```

---

# Model Deployment

Active models are stored under:

```text
deployments/
```

Each deployment contains:

* Model Artifact
* Feature Encoder
* Metadata
* Threshold Configuration

---

# Logging

Application logs are written to:

```text
logs/
```

Examples:

* Training Logs
* Validation Logs
* Prediction Logs
* Deployment Logs

---

# Backup Strategy

Recommended backup targets:

```text
models/
deployments/
logs/
data/
```

Backup frequency:

* Daily for Development
* Hourly for Production

---

# Monitoring

Recommended future integrations:

* Prometheus
* Grafana
* ELK Stack
* OpenTelemetry

---

# Security Considerations

Recommended enterprise controls:

* SSO Authentication
* RBAC
* TLS Encryption
* Audit Trails
* Secure Model Storage
* Backup and Recovery

---

# Troubleshooting

## Missing Model

Verify the active deployment exists under:

```text
deployments/
```

---

## Missing Dependencies

Reinstall dependencies:

```bash
pip install -r requirements.txt
```

---

## Streamlit Startup Issues

Verify:

```bash
python --version
streamlit --version
```

Expected Python version:

```text
Python 3.11.x
```

---

# Version

Current Release

```text
v1.0.0
```
