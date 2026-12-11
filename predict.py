
import joblib
from pathlib import Path

from src.preprocessing.clean_text import clean_text

# Model paths
MODEL_DIR = Path("models")

MODEL_PATH = MODEL_DIR / "ticket_model.pkl"
VECTORIZER_PATH = MODEL_DIR / "tfidf_vectorizer.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)

# Load TF-IDF vectorizer
vectorizer = joblib.load(VECTORIZER_PATH)


def predict_ticket(ticket_description):

    # Clean input text
    cleaned_text = clean_text(ticket_description)

    # Convert text into TF-IDF features
    text_vector = vectorizer.transform([cleaned_text])

    # Predict ticket category
    prediction = model.predict(text_vector)[0]

    # Get prediction confidence
    probabilities = model.predict_proba(text_vector)[0]
    confidence = max(probabilities) * 100

    return prediction, confidence


if __name__ == "__main__":

    print("SUPPORT TICKET CLASSIFIER")
    print("------------------------")

    ticket = input("Enter customer ticket description: ")

    if not ticket.strip():
        print("Please enter a valid ticket description.")
    else:
        category, confidence = predict_ticket(ticket)

        print("\nPrediction Result")
        print("----------------")
        print("Ticket Category:", category)
        print("Confidence:", round(confidence, 2), "%")
