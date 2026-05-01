"""
LR + TF-IDF Model Module

Handles:
--------
- Vectorization (train-only fit)
- Model training
- Evaluation
- Diagnostics (ROC, PR, threshold, feature importance)
"""

import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    confusion_matrix,
    roc_curve,
    auc,
    precision_recall_curve
)
from shared.config.constants import LABELS, LABEL_ORDER

POS_LABEL = LABELS["POS"]   # "No Tech Data"
NEG_LABEL = LABELS["NEG"]   # "Tech Data"

# ============================================================
# TRAIN + VECTORIZE (NO DATA LEAKAGE)
# ============================================================

def train_lr_tfidf(X_train_text, X_test_text, y_train, params=None):
    params = params or {}

    vectorizer = TfidfVectorizer(
        max_features=params.get("max_features", 3000),
        ngram_range=params.get("ngram_range", (1, 2)),
        min_df=params.get("min_df", 2),
        stop_words="english"
    )

    # ✅ Fit only on training data
    X_train_vec = vectorizer.fit_transform(X_train_text)
    X_test_vec = vectorizer.transform(X_test_text)

    model = LogisticRegression(
        C=params.get("C", 1.0),
        max_iter=params.get("max_iter", 500),
        solver=params.get("solver", "liblinear"),
        class_weight="balanced",
        random_state=42
    )

    model.fit(X_train_vec, y_train)

    return model, vectorizer, X_train_vec, X_test_vec


# ============================================================
# EVALUATION + INSIGHTS
# ============================================================

def fit_and_evaluate(model, vectorizer, X_train, X_test, y_train, y_test, params=None):
    params = params or {}

    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)

    nontech_index = list(model.classes_).index(POS_LABEL)
    nontech_probs = probs[:, nontech_index]

    # ================= METRICS =================
    accuracy = accuracy_score(y_test, preds)

    precision = precision_score(
        y_test, preds, pos_label=POS_LABEL, zero_division=0
    )

    recall = recall_score(
        y_test, preds, pos_label=POS_LABEL, zero_division=0
    )

    cm = confusion_matrix(
        y_test, 
        preds,
        labels=LABEL_ORDER
    )

    # ================= ROC =================
    y_binary = (y_test == NEG_LABEL).astype(int)
    fpr, tpr, _ = roc_curve(y_binary, nontech_probs)
    roc_auc = auc(fpr, tpr)

    # ================= PR =================
    precision_vals, recall_vals, _ = precision_recall_curve(y_binary, nontech_probs)

    # ================= FEATURE IMPORTANCE =================
    feature_names = vectorizer.get_feature_names_out()
    coefs = model.coef_[0]

    top_pos = np.argsort(coefs)[-15:]
    top_neg = np.argsort(coefs)[:15]

    features = {
        "drives_nontech": [(feature_names[i], coefs[i]) for i in top_pos[::-1]],
        "drives_tech": [(feature_names[i], coefs[i]) for i in top_neg]
    }

    # ================= THRESHOLD ANALYSIS =================
    thresholds = np.linspace(0.5, 0.9, 8)  # aligned with your earlier logic

    coverage = []
    precision_list = []

    for t in thresholds:
        mask = nontech_probs >= t

        if mask.sum() == 0:
            coverage.append(0)
            precision_list.append(0)
            continue

        selected = y_test[mask]

        prec = (selected == NEG_LABEL).mean()
        cov = mask.sum() / len(y_test)

        coverage.append(cov)
        precision_list.append(prec)

    # ================= CONFIDENCE BANDS =================
    bands = {
        ">0.85": int((nontech_probs > 0.85).sum()),
        "0.6–0.85": int(((nontech_probs >= 0.6) & (nontech_probs <= 0.85)).sum()),
        "<0.6": int((nontech_probs < 0.6).sum())
    }

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "confusion_matrix": cm,
        "plots": {
            "roc": (fpr, tpr, roc_auc),
            "pr": (precision_vals, recall_vals),
            "features": features,
            "threshold_curve": (thresholds, coverage, precision_list),
            "confidence_bands": bands,
            "probabilities": nontech_probs,
            "y_test": y_test
        }
    }