
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"

df = pd.read_csv(DATA_PATH)

for category in sorted(df["Ticket Type"].unique()):

    print("\n" + "=" * 75)
    print("CATEGORY:", category)
    print("=" * 75)

    category_df = df[df["Ticket Type"] == category]

    samples = category_df.sample(
        n=min(15, len(category_df)),
        random_state=10
    )

    for i, (_, row) in enumerate(samples.iterrows(), 1):

        print(f"\n{i}. {row['Ticket Description']}")
        print("-" * 60)

print("\n========== INSPECTION COMPLETED ==========")
