
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"

df = pd.read_csv(DATA_PATH)

df["Ticket Description"] = (
    df["Ticket Description"].fillna("").str.strip().str.lower()
)

duplicates = df[
    df.duplicated("Ticket Description", keep=False)
].sort_values("Ticket Description")

print("\n===== DUPLICATE DESCRIPTION ANALYSIS =====\n")

print("Total duplicate rows:", len(duplicates))

print("\nSame description with different categories:")

conflicts = (
    duplicates.groupby("Ticket Description")["Ticket Type"]
    .nunique()
)

conflicts = conflicts[conflicts > 1]

print("Conflicting descriptions:", len(conflicts))

if len(conflicts) > 0:
    for description in conflicts.index[:10]:
        rows = df[df["Ticket Description"] == description]

        print("\nDescription:", description[:200])
        print("Categories:", rows["Ticket Type"].unique())

print("\n===== CHECK COMPLETED =====")
