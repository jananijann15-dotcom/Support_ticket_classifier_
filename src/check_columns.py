
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"

df = pd.read_csv(DATA_PATH)

print("DATASET COLUMNS:")
print(df.columns.tolist())

print("\nTICKET SUBJECT SAMPLES:")

for category in sorted(df["Ticket Type"].unique()):
    print("\nCATEGORY:", category)

    samples = df[df["Ticket Type"] == category].sample(
        n=5, random_state=42
    )

    for _, row in samples.iterrows():
        print("Subject:", row["Ticket Subject"])
        print("Description:", str(row["Ticket Description"])[:200])
        print("-" * 40)
