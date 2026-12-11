
import pandas as pd
import joblib
import json

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# File paths
DATA_PATH = Path("dataset/processed/cleaned_tickets.csv")
MODEL_DIR = Path("models")
REPORT_DIR = Path("reports")

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_PATH)

X = df["Cleaned Description"]
y = df["Ticket Type"]

# Load TF-IDF vectorizer and trained model
vectorizer = joblib.load(MODEL_DIR / "tfidf_vectorizer.pkl")
model = joblib.load(MODEL_DIR / "ticket_model.pkl")

# Transform descriptions
X_tfidf = vectorizer.transform(X)

# Use the same split settings as training
_, X_test, _, y_test = train_test_split(
    X_tfidf,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Predict test data
y_pred = model.predict(X_test)

# Calculate metrics
accuracy = accuracy_score(y_test, y_pred)

report = classification_report(
    y_test,
    y_pred,
    output_dict=True,
    zero_division=0
)

matrix = confusion_matrix(y_test, y_pred).tolist()

# Save evaluation results
results = {
    "accuracy": accuracy,
    "classification_report": report,
    "confusion_matrix": matrix
}

with open(REPORT_DIR / "evaluation_results.json", "w") as file:
    json.dump(results, file, indent=4)

print("Model Evaluation Completed!")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))
print("\nConfusion Matrix:")
print(matrix)

print("\nResults saved to reports/evaluation_results.json")
