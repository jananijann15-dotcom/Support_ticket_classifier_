
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"

df = pd.read_csv(DATA_PATH)

text = df["Ticket Description"].fillna("").astype(str)

# Check generic descriptions
generic_patterns = [
    "i'm having an issue with the",
    "please assist.",
    "{product_purchased}",
    "{id}"
]

print("\n========== DATA QUALITY REPORT ==========")

print("Total records:", len(df))

for pattern in generic_patterns:
    count = text.str.lower().str.contains(
        pattern.lower(),
        regex=False
    ).sum()

    print(f"{pattern}: {count} records")

# Check short descriptions
short_count = text.str.strip().str.len().lt(20).sum()

print("\nVery short descriptions:", short_count)

# Check category distribution
print("\nCategory distribution:")
print(df["Ticket Type"].value_counts())

print("\n========== REPORT COMPLETED ==========")
