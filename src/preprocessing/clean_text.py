
import re
import pandas as pd
from pathlib import Path

INPUT_PATH = Path("dataset/raw/tickets_data.csv")
OUTPUT_PATH = Path("dataset/processed/cleaned_tickets.csv")


def clean_text(text):
    if pd.isna(text):
        return ""

    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def main():
    df = pd.read_csv(INPUT_PATH)

    print("Original dataset shape:", df.shape)

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove rows with missing target or description
    df = df.dropna(
        subset=["Ticket Description", "Ticket Type"]
    )

    # Clean ticket descriptions
    df["Cleaned Description"] = df["Ticket Description"].apply(
        clean_text
    )

    # Remove empty descriptions
    df = df[df["Cleaned Description"] != ""]

    # Create output folder
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Save processed dataset
    df.to_csv(OUTPUT_PATH, index=False)

    print("Cleaned dataset shape:", df.shape)
    print("Cleaned descriptions:")
    print(df[["Ticket Description", "Cleaned Description"]].head(5))

    print("\nCleaned dataset saved successfully!")
    print("Output:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
