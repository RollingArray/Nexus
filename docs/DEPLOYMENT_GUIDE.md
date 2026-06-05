# DataLense Deployment Guide

## Overview

This guide describes how to deploy DataLense in local, development, and enterprise environments.

---

# Prerequisites

Minimum Requirements

* Python 3.10+
* 8 GB RAM
* 2 CPU Cores
* 2 GB Free Disk Space

Recommended

* Python 3.11
* 16 GB RAM
* SSD Storage

---

# Installation

## Clone Repository

```bash
git clone <repository-url>

cd Data-Lense-Platform
```

---

## Create Virtual Environment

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

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Folder Preparation

Ensure the following directories exist.

```text
data/
logs/
models/
deployments/
```

Create them if missing.

```bash
mkdir data logs models deployments
```

---

# Configuration

Shared platform configuration resides under:

```text
shared/config/
```

Key configuration areas:

* Labels
* Paths
* Application Metadata
* Navigation
* Icons
* Deployment Settings

---

# Launch Application

From repository root:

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

## Option 1

Internal VM

Recommended for:

* Proof of Concept
* Internal teams
* Small user groups

---

## Option 2

Docker

Example:

```dockerfile
FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 8501

CMD ["streamlit", "run", "apps/platform_studio/app.py"]
```

Build

```bash
docker build -t datalense .
```

Run

```bash
docker run -p 8501:8501 datalense
```

---

## Option 3

Kubernetes

Recommended for:

* Enterprise deployment
* Multi-user environments
* High availability

Potential future architecture:

```text
Ingress
   │
   ▼
DataLense Pods
   │
   ▼
Shared Storage
```

---

# Model Deployment

Active models are stored under:

```text
deployments/
```

Each deployment contains:

* Model Artifact
* Vectorizer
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

Backup Frequency

* Daily for development
* Hourly for production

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

Verify active deployment exists:

```text
deployments/
```

---

## Missing Dependencies

Reinstall:

```bash
pip install -r requirements.txt
```

---

## Streamlit Startup Issues

Verify:

```bash
python --version
```

and

```bash
streamlit --version
```

---

# Version

Current Release

v1.0.0
