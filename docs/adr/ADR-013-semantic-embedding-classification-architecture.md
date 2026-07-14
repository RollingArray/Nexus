# ADR-013: Semantic Embedding Classification Architecture

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall support semantic embedding-based feature generation in addition to traditional TF-IDF vectorization.

Feature generation shall be treated as an independent architectural layer, allowing semantic representations to be combined with multiple machine learning classifiers.

The initial semantic classification pipeline shall use:

```text
MiniLM
    ↓
Sentence Embeddings
    ↓
Logistic Regression
    ↓
Classification
```

---

## Why

* Improve semantic understanding of metadata
* Reduce dependency on exact vocabulary matches
* Improve classification robustness
* Support future NLP capabilities
* Enable extensible feature generation strategies

---

## Responsibilities

### Training Studio

* Generate semantic embeddings
* Train embedding-based classifiers
* Capture embedding model metadata

### Validation Studio

* Evaluate embedding-based models
* Compare semantic and vocabulary-based approaches
* Assess deployment readiness

### Model Registry Studio

* Register embedding-based models
* Preserve embedding metadata
* Support model promotion workflows

### Prediction Studio

* Generate embeddings during inference
* Execute embedding-based predictions
* Surface confidence metrics

---

## Architecture

### TF-IDF Classification Pipeline

```text
Text
  ↓
TF-IDF Vectorizer
  ↓
Classifier
  ↓
Prediction
```

### Semantic Classification Pipeline

```text
Text
  ↓
Embedding Model
  ↓
Dense Vector Representation
  ↓
Classifier
  ↓
Prediction
```

---

## Architectural Principles

### Separation of Concerns

Feature generation shall remain independent from classifier implementation.

Examples:

```text
MiniLM + Logistic Regression
MiniLM + SVM
MiniLM + XGBoost
```

Future classifier changes shall not require embedding infrastructure changes.

### Extensibility

Embedding models shall be replaceable without impacting downstream workflows.

Examples:

```text
MiniLM
E5
MPNet
BGE
Instructor
```

### Consistent Lifecycle Management

Embedding-based models shall participate in the same lifecycle processes as existing TF-IDF models.

```text
Training
Validation
Registry
Deployment
Prediction
```

---

## Benefits

* Improved semantic classification
* Better generalization to unseen data
* Reduced vocabulary sensitivity
* Foundation for future NLP capabilities
* Extensible architecture

---

## Tradeoffs

* Larger model artifacts
* Increased training time
* Additional runtime dependencies
* Reduced vocabulary-level explainability

---

## Non-Goals

* Transformer fine-tuning
* Large language model training
* GPU-dependent deployment
* Replacement of TF-IDF pipelines

---

## Related ADRs

* ADR-011 Model Explainability Strategy
* ADR-012 Python Runtime Standardization
* ADR-014 Feature Type Abstraction Strategy

---