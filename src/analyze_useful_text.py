
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"

df = pd.read_csv(DATA_PATH)

text = df["Ticket Description"].fillna("").astype(str)

# Remove common generic phrases for analysis only
generic_phrases = [
    "i'm having an issue with the {product_purchased}. please assist.",
    "{product_purchased}",
    "{id}"
]

def analyze_text(description):
    cleaned = description.lower()

    for phrase in generic_phrases:
        cleaned = cleaned.replace(phrase, "")

    return cleaned.strip()

df["Useful Text"] = text.apply(analyze_text)

# Check remaining text
df["Useful Length"] = df["Useful Text"].str.len()

print("\n========== USEFUL TEXT ANALYSIS ==========")

print("Total records:", len(df))

print(
    "Records with useful remaining text:",
    (df["Useful Length"] > 20).sum()
)

print(
    "Records with almost no remaining text:",
    (df["Useful Length"] <= 20).sum()
)

print("\n========== CATEGORY-WISE ANALYSIS ==========")

for category in sorted(df["Ticket Type"].unique()):

    category_df = df[df["Ticket Type"] == category]

    useful = category_df[category_df["Useful Length"] > 20]

    print("\nCategory:", category)
    print("Total:", len(category_df))
    print("Potentially useful:", len(useful))

    for description in useful["Useful Text"].head(3):
        print("\nSample:", description[:300])

print("\n========== ANALYSIS COMPLETED ==========")
