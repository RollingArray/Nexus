
### Frequently Asked Questions

---

#### General

###### What is this platform?

The platform is an AI-powered metadata classification platform that automates the classification of enterprise metadata while maintaining governance and explainability.

---

###### Who should use this platform?

The platform is designed for:

- Data Stewards
- Metadata Teams
- Business Analysts
- Subject Matter Experts (SMEs)
- Governance Teams
- ML Engineers

---

#### Datasets

###### What file formats are supported?

Currently this platform supports Microsoft Excel (.xlsx) datasets for metadata onboarding.

###### Can I modify a dataset after registration?

Yes. Updated datasets can be uploaded and governed through Dataset Studio.

---

#### Models

###### Which algorithms are currently supported?

The platform currently supports machine learning classification pipelines based on Scikit-learn and XGBoost.

###### Can multiple models exist simultaneously?

Yes. Multiple versions can be registered, although only one model is designated as the Active Model for production predictions.

---

#### Validation

###### What is the deployment threshold?

The deployment threshold defines the minimum confidence required for automatic classification.

Records below the threshold are routed for business review.

---

###### Why are some records sent for manual review?

Low-confidence predictions are intentionally routed to the review queue to maintain business accuracy and governance.

---

#### Prediction

###### Can predictions be exported?

Yes. Prediction results can be exported for downstream analysis and business review.

###### Are predictions auditable?

Yes. The platform maintains prediction metadata, model versions, and validation history to support auditability.

---

#### Documentation

###### Where should new users begin?

Start with the **Getting Started** guide, then review the **End-to-End Workflow**, followed by the documentation for your specific role.

---

#### Support

If your question is not covered here, contact the platform owner or consult the latest release notes.