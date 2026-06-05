# DataLense User Guide

## Introduction

Welcome to DataLense.

DataLense is an AI-powered enterprise platform that helps organizations classify metadata, automate review workflows, and measure operational efficiency using machine learning.

---

# Platform Navigation

The platform contains five studios.

## Dataset Studio

Manage and prepare datasets.

Purpose:

* Upload datasets
* Inspect data quality
* Prepare training data

---

## Training Studio

Train classification models.

Purpose:

* Generate model artifacts
* Evaluate training performance
* Produce deployable models

---

## Model Registry Studio

Manage model inventory.

Purpose:

* Register models
* Track versions
* Manage deployments

---

## Model Validation Studio

Validate model quality.

Purpose:

* Evaluate performance
* Tune thresholds
* Analyze confidence distributions

---

## Model Prediction Studio

Execute runtime predictions.

Purpose:

* Classify new datasets
* Generate review queues
* Measure automation coverage
* Estimate operational savings

---

# Running Predictions

## Step 1

Navigate to:

```text
Model Prediction Studio
```

---

## Step 2

Review active deployment.

The Active Deployment section displays:

* Active Model ID
* Deployment Threshold
* Deployment Status

---

## Step 3

Upload Dataset

Supported Formats

* CSV
* XLSX

---

## Step 4

Select Text Columns

Choose columns containing:

* Technical Names
* Business Names
* Descriptions
* Definitions
* Metadata

These columns will be combined for AI analysis.

---

## Step 5

Execute Prediction

Click:

```text
Run Prediction
```

The system will:

1. Load deployed model
2. Generate features
3. Run inference
4. Apply threshold
5. Generate classifications

---

# Understanding Results

## Prediction Summary

Displays:

* Total Records
* Predicted No Tech Fields
* Predicted Tech Fields
* Average Confidence

---

## Confidence Distribution

Shows confidence spread across records.

Purpose:

* Identify uncertainty
* Detect prediction quality issues

---

## Threshold Impact

Shows effect of threshold changes.

Purpose:

* Tune automation coverage
* Balance risk and efficiency

---

## Results Table

Provides record-level predictions.

Includes:

* Prediction
* Confidence
* Recommended Action

---

# Downloading Results

Available exports:

## Prediction Results

Complete classified dataset.

---

## Review Queue

Records requiring manual review.

---

# Operational Efficiency Simulation

The ROI simulator estimates operational benefits.

Configurable Inputs:

* Review Time
* SME Cost
* Monthly Volume
* Review Queue %
* Audit Sampling %
* Labor Inflation %

Outputs:

* Monthly Savings
* Annual Savings
* Five-Year Savings
* Cost Trend Forecast

---

# Interpreting Classifications

## Auto Process

Indicates the record can proceed through automated workflows.

---

## Needs Review

Indicates the record requires SME validation.

---

# Best Practices

Recommended:

* Use descriptive metadata
* Include business definitions
* Validate low-confidence predictions
* Monitor review queue size
* Periodically retrain models

---

# Common Questions

## Why are some records routed to review?

Possible reasons:

* Low confidence
* Ambiguous terminology
* Limited training coverage

---

## Why does confidence vary?

Confidence depends on:

* Training data quality
* Metadata quality
* Threshold configuration

---

## Can thresholds be changed?

Yes.

Threshold tuning can be performed in Model Validation Studio before deployment.

---

# Disclaimer

Predictions are probabilistic and should be reviewed before being used in production or business-critical workflows.

DataLense is intended to assist operational decision-making, not replace human judgment.

---

# Support

For support, contact the DataLense platform administrators or development team.
