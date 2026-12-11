
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset paths
RAW_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"
PROCESSED_PATH = BASE_DIR / "dataset" / "processed" / "cleaned_tickets.csv"

# Load datasets
raw_df = pd.read_csv(RAW_PATH)
processed_df = pd.read_csv(PROCESSED_PATH)

# 1. RAW DATASET
print("\n========== RAW DATASET ==========")

print("Total records:", len(raw_df))
print("\nCategory counts:")
print(raw_df["Ticket Type"].value_counts())

print("\nRaw dataset samples:")

for category in sorted(raw_df["Ticket Type"].dropna().unique()):
    category_df = raw_df[raw_df["Ticket Type"] == category]

    print("\n" + "=" * 60)
    print("CATEGORY:", category)
    print("=" * 60)

    samples = category_df.sample(
        n=min(3, len(category_df)),
        random_state=42
    )

    for _, row in samples.iterrows():
        print("\nDescription:")
        print(row["Ticket Description"])
        print("-" * 50)


# 2. PROCESSED DATASET
print("\n========== PROCESSED DATASET ==========")

print("Total records:", len(processed_df))
print("\nCategory counts:")
print(processed_df["Ticket Type"].value_counts())

print("\nProcessed dataset samples:")

for category in sorted(processed_df["Ticket Type"].dropna().unique()):
    category_df = processed_df[
        processed_df["Ticket Type"] == category
    ]

    print("\n" + "=" * 60)
    print("CATEGORY:", category)
    print("=" * 60)

    samples = category_df.sample(
        n=min(3, len(category_df)),
        random_state=42
    )

    for _, row in samples.iterrows():
        print("\nDescription:")
        print(row["Ticket Description"])
        print("-" * 50)


# 3. COMPARISON SUMMARY
print("\n========== COMPARISON SUMMARY ==========")

print("Raw records:", len(raw_df))
print("Processed records:", len(processed_df))

print(
    "Raw missing descriptions:",
    raw_df["Ticket Description"].isna().sum()
)

print(
    "Processed missing descriptions:",
    processed_df["Ticket Description"].isna().sum()
)

print(
    "Raw duplicate descriptions:",
    raw_df["Ticket Description"].duplicated().sum()
)

print(
    "Processed duplicate descriptions:",
    processed_df["Ticket Description"].duplicated().sum()
)

print("\n========== CHECK COMPLETED ==========")
