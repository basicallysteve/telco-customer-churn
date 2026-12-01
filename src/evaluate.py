import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    ConfusionMatrixDisplay,
)

from models import THRESHOLD


def threshold_predict(model, X, threshold=THRESHOLD):
    prob = model.predict_proba(X)[:, 1]
    return (prob >= threshold).astype(int)


def eval_metrics(y_true, y_pred):
    return {
        "Accuracy": round(accuracy_score(y_true, y_pred), 4),
        "Precision": round(precision_score(y_true, y_pred, zero_division=0), 4),
        "Recall": round(recall_score(y_true, y_pred, zero_division=0), 4),
        "F1": round(f1_score(y_true, y_pred, zero_division=0), 4),
    }


def evaluate_all(pipelines, X_train, y_train, X_test, y_test, threshold=THRESHOLD):
    results = []
    for name, pipeline in pipelines.items():
        pipeline.fit(X_train, y_train)
        y_pred = threshold_predict(pipeline, X_test, threshold)
        metrics = eval_metrics(y_test, y_pred)
        metrics["Model"] = name
        results.append(metrics)
    return pd.DataFrame(results)[["Model", "Accuracy", "Precision", "Recall", "F1"]]


def plot_comparison(result_df, threshold=THRESHOLD):
    ax = result_df.set_index("Model")[["Accuracy", "Precision", "Recall", "F1"]].plot(
        kind="bar", figsize=(10, 5)
    )
    ax.set_title(f"Model Performance Comparison (Threshold = {threshold})")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=30, ha="right")
    ax.set_ylim(0, 1)
    plt.tight_layout()
    plt.show()


def show_confusion_matrix(model, X_test, y_test, title="Confusion Matrix", threshold=THRESHOLD):
    y_pred = threshold_predict(model, X_test, threshold)
    ConfusionMatrixDisplay.from_predictions(
        y_test,
        y_pred,
        display_labels=["No Churn", "Churn"],
        cmap="Blues",
    )
    plt.title(title)
    plt.show()


def churn_f1_scorer(model, X, y_true, threshold=THRESHOLD):
    """Custom scorer for GridSearchCV that applies the classification threshold."""
    y_pred = threshold_predict(model, X, threshold)
    return f1_score(y_true, y_pred, zero_division=0)
