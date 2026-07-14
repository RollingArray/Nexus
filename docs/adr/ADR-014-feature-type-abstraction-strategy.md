# ADR-014: Feature Type Abstraction Strategy

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall treat feature generation as a first-class architectural concern.

All classification pipelines shall declare an explicit feature type that determines how features are generated, persisted, validated, and consumed during inference.

Supported feature types:

```text id="dsg6q4"
tfidf
embedding
```

Feature type shall be managed as model metadata and used throughout the model lifecycle.

---

## Why

* Support multiple feature generation strategies
* Decouple classifiers from feature generation
* Enable semantic embedding architectures
* Simplify platform extensibility
* Standardize model lifecycle behavior

---

## Responsibilities

### Training Studio

* Generate features based on feature type
* Persist feature generation metadata
* Train feature-type compatible classifiers

### Validation Studio

* Validate models using appropriate feature generation workflows
* Support feature-type aware evaluation

### Model Registry Studio

* Preserve feature type metadata
* Support comparison across model families

### Prediction Studio

* Execute feature-type specific inference pipelines
* Load required feature generation artifacts

---

## Supported Feature Types

### TF-IDF

Feature generation:

```text id="fsg8z7"
Text
  ↓
TF-IDF Vectorizer
  ↓
Sparse Feature Matrix
```

Artifacts:

```text id="dvr6r4"
model.pkl
vectorizer.pkl
metadata.json
```

Explainability:

```text id="r6jvyn"
Feature Importance
Coefficient Analysis
Vocabulary Insights
```

### Embedding

Feature generation:

```text id="2mpsyz"
Text
  ↓
Embedding Model
  ↓
Dense Vector Representation
```

Artifacts:

```text id="kpytq6"
model.pkl
metadata.json
```

Embedding models are loaded through platform embedding services rather than persisted vectorizer artifacts.

Explainability:

```text id="dy5mya"
Confidence Metrics
Validation Metrics
Operational Performance
```

---

## Architectural Principles

### Feature Generation Independence

Classifiers shall not depend on a specific feature generation strategy.

Examples:

```text id="3sw26h"
TF-IDF + Logistic Regression
TF-IDF + Linear SVM
TF-IDF + Random Forest
TF-IDF + XGBoost

MiniLM + Logistic Regression
```

### Lifecycle Consistency

All models shall participate in a common lifecycle regardless of feature type.

```text id="1g8i2o"
Training
Validation
Registry
Deployment
Prediction
```

### Metadata-Driven Execution

Feature generation behavior shall be determined using model metadata rather than hardcoded pipeline logic.

Examples:

```text id="mkn6i4"
feature_type = tfidf

feature_type = embedding
```

---

## Benefits

* Extensible platform architecture
* Consistent model lifecycle management
* Simplified future model onboarding
* Reduced coupling between components
* Support for semantic and vocabulary-based models

---

## Tradeoffs

* Additional metadata management
* Increased execution branching
* More complex testing requirements

---

## Non-Goals

* Automatic feature type conversion
* Cross-feature model migration
* Dynamic runtime feature type switching

---

## Related ADRs

* ADR-011 Model Explainability Strategy
* ADR-013 Semantic Embedding Classification Architecture
* ADR-005 Model Registry Governance
* ADR-007 Metadata-Driven Asset Management