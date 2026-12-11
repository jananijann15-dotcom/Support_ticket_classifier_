
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"
OUTPUT_PATH = BASE_DIR / "dataset" / "processed" / "experimental_tickets.csv"

df = pd.read_csv(INPUT_PATH)

# Remove rows with missing descriptions or categories
df = df.dropna(subset=["Ticket Description", "Ticket Type"]).copy()

# Normalize text for duplicate comparison
df["description_key"] = (
    df["Ticket Description"]
    .astype(str)
    .str.strip()
    .str.lower()
)

# Identify descriptions associated with multiple categories
label_counts = df.groupby("description_key")["Ticket Type"].nunique()

conflicting_keys = label_counts[label_counts > 1].index

print("Original records:", len(df))
print("Conflicting descriptions:", len(conflicting_keys))

# Exclude conflicting descriptions
clean_df = df[
    ~df["description_key"].isin(conflicting_keys)
].copy()

# Keep one copy of each identical description
clean_df = clean_df.drop_duplicates(
    subset=["description_key"],
    keep="first"
)

# Remove temporary comparison column
clean_df = clean_df.drop(columns=["description_key"])

# Save experimental dataset
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
clean_df.to_csv(OUTPUT_PATH, index=False)

print("\n===== EXPERIMENTAL DATASET =====")
print("Remaining records:", len(clean_df))
print("\nCategory distribution:")
print(clean_df["Ticket Type"].value_counts())

print("\nSaved to:", OUTPUT_PATH)
