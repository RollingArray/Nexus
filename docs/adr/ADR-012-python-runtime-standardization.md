# ADR-012: Python Runtime Standardization

## Status

Accepted

## Author

Ranjoy Sen

---

## Decision

The platform shall standardize on Python 3.11 as the supported runtime version for development, testing, and deployment.

All platform documentation, installation procedures, and deployment artifacts shall target Python 3.11.

---

## Why

* Ensure dependency compatibility
* Support machine learning libraries
* Support NLP and embedding frameworks
* Reduce environment-related issues
* Simplify onboarding and deployment

---

## Responsibilities

### Development Environment

* Use Python 3.11
* Create Python 3.11 virtual environments
* Validate dependency compatibility

### Documentation

* Reference Python 3.11 installation procedures
* Document supported runtime versions
* Maintain runtime guidance

### Deployment

* Use Python 3.11 containers
* Use Python 3.11 virtual environments
* Validate deployment compatibility

---

## Runtime Principles

### Single Supported Runtime

Python 3.11 is the official platform runtime.

### Compatibility First

Runtime decisions shall prioritize ecosystem compatibility over adopting the newest language versions.

### Predictable Deployments

Development and production environments should use the same supported runtime.

### Future Review

Python version upgrades shall be evaluated only after dependency compatibility is verified.

---

## Supported Technologies

Python 3.11 provides stable compatibility for:

```text id="r5y9a5"
Streamlit
Scikit-Learn
XGBoost
Pandas
NumPy
PyTorch
Sentence Transformers
Transformers
```

---

## Benefits

* Stable dependency ecosystem
* Reduced installation issues
* Consistent developer experience
* Predictable deployment behavior
* Improved NLP readiness

---

## Tradeoffs

* Delayed adoption of newer Python features
* Periodic runtime review required
* Version upgrade planning required

---

## Non-Goals

* Supporting every Python version
* Immediate adoption of newly released runtimes
* Maintaining compatibility with unsupported environments

---

## Related ADRs

* ADR-003 Shared Platform Services
* ADR-011 Model Explainability Strategy
