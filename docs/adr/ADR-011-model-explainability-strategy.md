# ADR-011: Model Explainability Strategy

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall prioritize explainable machine learning models and prediction workflows to support governance, auditability, and stakeholder trust.

Model selection shall consider explainability as a primary evaluation criterion alongside predictive performance.

Explainability requirements may vary depending on the feature generation strategy employed by the model. The platform recognizes both interpretable feature representations (e.g., TF-IDF) and semantic embedding representations (e.g., MiniLM) as valid approaches, provided appropriate explainability mechanisms are available.

---

## Why

* Increase stakeholder confidence
* Support deployment governance
* Enable prediction transparency
* Simplify model reviews
* Improve operational adoption

---

## Responsibilities

### Training Studio

* Train explainable models
* Generate model diagnostics
* Capture explainability artifacts appropriate to the selected feature type

### Validation Studio

* Evaluate model performance
* Assess deployment readiness
* Support threshold analysis

### Model Registry Studio

* Surface model metadata
* Support model comparison
* Enable promotion decisions

### Prediction Studio

* Provide confidence visibility
* Support review workflows
* Surface prediction rationale where possible

---

## Explainability Principles

### Explainability First

Models should provide understandable reasoning for predictions whenever possible.

### Governance Over Complexity

Model complexity should not outweigh explainability benefits.

### Trust Through Transparency

Users should understand why a prediction was generated.

### Performance Balance

Accuracy improvements should be evaluated alongside explainability tradeoffs.

---

## Approved Model Families

### Linear Models

Examples:

```text id="x9r2s7"
Logistic Regression
Linear SVM
MiniLM + Logistic Regression
```

Preferred for:

```text id="k1tvqp"
Transparent decision boundaries
Confidence-based decision making
```
Feature importance and coefficient analysis are available only when using interpretable feature representations such as TF-IDF.

### Tree-Based Models

Examples:

```text id="a3yqpf"
Random Forest
XGBoost
```

Preferred for:

```text id="kzyo2x"
Feature importance
Non-linear relationships
Higher predictive flexibility
```

---

## Explainability Mechanisms

Examples:

```text id="jkl9yu"
Feature Importance
Confidence Scores
Threshold Analysis
Confusion Matrix Analysis
Precision and Recall Metrics
External Validation Analysis
```

Future capabilities may include:

```text id="4l3u2p"
Similarity-Based Explanations
Model Comparison Reports
Prediction Evidence Views
```

---

## Explainability by Feature Type

The platform supports multiple feature generation strategies. Explainability capabilities vary depending on the underlying feature representation.

### TF-IDF Models

Examples:

```text
Logistic Regression
Linear SVM
Random Forest
XGBoost
```

Explainability capabilities:

```text
Feature Importance
Coefficient Analysis
Vocabulary-Level Insights
Confidence Scores
Threshold Analysis
Confusion Matrix Analysis
```

These models provide direct visibility into influential terms and features that contribute to classification decisions.

### Semantic Embedding Models

Examples:

```text
MiniLM + Logistic Regression
```

Explainability capabilities:

```text
Confidence Scores
Threshold Analysis
Confusion Matrix Analysis
Precision and Recall Metrics
External Validation Results
```

Embedding-based models transform text into dense semantic vectors. Individual embedding dimensions do not directly map to human-readable vocabulary terms.

As a result, vocabulary-level feature importance and coefficient interpretation are not considered reliable explainability mechanisms for embedding-based models.

---

### Explainability Guidance

When evaluating embedding-based models, trust should be established through:

```text
Validation Performance
Precision
Recall
Confusion Matrix Analysis
Confidence Distribution
Operational Outcomes
```

Rather than attempting to infer meaning from embedding dimensions.

Future platform capabilities may introduce advanced explainability techniques for embedding-based models, including:

```text
Similarity-Based Explanations
Nearest Neighbor Evidence
SHAP-Based Analysis
Prediction Evidence Views
Semantic Attribution Techniques
```
---

## Benefits

* Improved stakeholder trust
* Easier deployment approvals
* Better governance alignment
* Simpler model reviews
* Increased operational adoption

---

## Tradeoffs

* May exclude highly complex models
* Potentially lower maximum accuracy
* Additional explainability requirements

---

## Non-Goals

* Black-box model deployment without justification
* Explainability at the expense of acceptable performance
* Mandatory support for every machine learning algorithm

---

## Related ADRs

* ADR-005 Model Registry Governance
* ADR-006 Active Deployment Strategy
* ADR-012 Python Runtime Standardization
