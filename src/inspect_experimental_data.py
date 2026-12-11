
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "dataset"
    / "processed"
    / "experimental_tickets.csv"
)

df = pd.read_csv(DATA_PATH)

print("TOTAL RECORDS:", len(df))

for category in sorted(df["Ticket Type"].unique()):
    print("\n" + "=" * 50)
    print("CATEGORY:", category)

    samples = df[df["Ticket Type"] == category].sample(
        n=5,
        random_state=42
    )

    for _, row in samples.iterrows():
        print("\nSUBJECT:", row["Ticket Subject"])
        print("DESCRIPTION:")
        print(str(row["Ticket Description"])[:400])
        print("-" * 40)

print("\nINSPECTION COMPLETED")
