
import pandas as pd
import joblib

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

# File paths
DATA_PATH = Path("dataset/processed/cleaned_tickets.csv")
MODEL_DIR = Path("models")

MODEL_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

# Get cleaned ticket descriptions
texts = df["Cleaned Description"].fillna("")

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

# Convert text into numerical features
X = vectorizer.fit_transform(texts)

# Save vectorizer and features
joblib.dump(
    vectorizer,
    MODEL_DIR / "tfidf_vectorizer.pkl"
)

joblib.dump(
    X,
    MODEL_DIR / "tfidf_features.pkl"
)

print("TF-IDF feature extraction completed!")
print("Number of tickets:", X.shape[0])
print("Number of features:", X.shape[1])
print("Vectorizer saved successfully!")
