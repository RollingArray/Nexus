"""
Training Engine

Handles:
- Data loading
- Model training
- Metric calculation
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


def train_model(dataset_path, algorithm, threshold):

    df = pd.read_excel(dataset_path)

    # -----------------------------
    # Build text
    # -----------------------------
    df["text"] = (
        df["Technical Field Name"].astype(str) + " " +
        df["Business Friendly Term Name"].astype(str) + " " +
        df["Definition"].astype(str)
    )

    X = df["text"]
    y = df["Tech Data Indicator (GT)"]

    # -----------------------------
    # Vectorization
    # -----------------------------
    vectorizer = TfidfVectorizer(max_features=5000)
    X_vec = vectorizer.fit_transform(X)

    # -----------------------------
    # Split
    # -----------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X_vec, y, test_size=0.2, random_state=42
    )

    # -----------------------------
    # Model (only LR for now)
    # -----------------------------
    model = LogisticRegression()
    model.fit(X_train, y_train)

    # -----------------------------
    # Predict
    # -----------------------------
    preds = model.predict(X_test)

    accuracy = accuracy_score(y_test, preds)
    precision = precision_score(y_test, preds, pos_label="No Tech Data", zero_division=0)
    recall = recall_score(y_test, preds, pos_label="No Tech Data", zero_division=0)

    cm = confusion_matrix(y_test, preds)

    # -----------------------------
    # Save function
    # -----------------------------
    def save_model():
        import joblib
        joblib.dump(model, "storage/models/model_latest.pkl")

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "confusion_matrix": cm,
        "save_model": save_model
    }