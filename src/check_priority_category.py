
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"

df = pd.read_csv(DATA_PATH)

print("\n===== TICKET PRIORITY DISTRIBUTION =====\n")
print(pd.crosstab(df["Ticket Priority"], df["Ticket Type"]))

print("\n===== PRIORITY VALUES =====\n")
print(df["Ticket Priority"].value_counts(dropna=False))

print("\n===== CHECK COMPLETED =====")
