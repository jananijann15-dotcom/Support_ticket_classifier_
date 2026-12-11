
import pandas as pd

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "dataset"
    / "processed"
    / "cleaned_tickets.csv"
)

df = pd.read_csv(DATA_PATH)

print("\n========== DATASET SUMMARY ==========\n")

print("Total records:", len(df))

print("\nCategory counts:")
print(df["Ticket Type"].value_counts())

print("\n========== CATEGORY-WISE SAMPLES ==========\n")

for category in sorted(df["Ticket Type"].dropna().unique()):

    category_df = df[df["Ticket Type"] == category]

    print("\n")
    print("=" * 60)
    print("CATEGORY:", category)
    print("Total records:", len(category_df))
    print("=" * 60)

    samples = category_df.sample(
        n=min(5, len(category_df)),
        random_state=42
    )

    for number, (_, row) in enumerate(samples.iterrows(), 1):

        print(f"\nSample {number}:")
        print(row["Ticket Description"])
        print("-" * 50)

print("\n========== DUPLICATE CHECK ==========")

print(
    "Duplicate descriptions:",
    df["Ticket Description"].duplicated().sum()
)

print("\n========== CHECK COMPLETED ==========")
