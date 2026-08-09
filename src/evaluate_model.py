import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

from config import (
    PROCESSED_DATA, MODEL_PATH, REPORT_DIR,
    NUMERIC_FEATURES, CATEGORICAL_FEATURES, TARGET, RANDOM_STATE
)

def evaluate():
    df = pd.read_csv(PROCESSED_DATA)
    model = joblib.load(MODEL_PATH)

    X = df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = df[TARGET]

    # Reproduce the same stratified holdout used during training.
    _, X_test, _, y_test = train_test_split(
        X, y,
        test_size=0.20,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    predictions = model.predict(X_test)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report = classification_report(y_test, predictions, digits=4)
    (REPORT_DIR / "classification_report.txt").write_text(report, encoding="utf-8")
    print(report)

    labels = ["BENIGN", "ATTACK"]
    cm = confusion_matrix(y_test, predictions, labels=labels)

    plt.figure(figsize=(7, 5))
    sns.heatmap(cm, annot=True, fmt="d", xticklabels=labels, yticklabels=labels)
    plt.title("Intrusion Detection Confusion Matrix — Holdout Test Set")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "confusion_matrix.png", dpi=160)
    plt.close()

    classifier = model.named_steps["classifier"]
    preprocessor = model.named_steps["preprocessor"]
    cat_names = list(
        preprocessor.named_transformers_["cat"]
        .get_feature_names_out(CATEGORICAL_FEATURES)
    )
    feature_names = NUMERIC_FEATURES + cat_names

    importance = pd.Series(
        classifier.feature_importances_,
        index=feature_names
    ).sort_values(ascending=False).head(15)

    plt.figure(figsize=(9, 6))
    importance.sort_values().plot(kind="barh")
    plt.title("Top Random Forest Feature Importances")
    plt.xlabel("Importance")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "feature_importance.png", dpi=160)
    plt.close()

if __name__ == "__main__":
    evaluate()
