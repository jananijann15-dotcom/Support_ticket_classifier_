
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"

df = pd.read_csv(DATA_PATH)

print("\n===== SUBJECT AND CATEGORY ANALYSIS =====\n")

result = pd.crosstab(
    df["Ticket Subject"],
    df["Ticket Type"]
)

print("SUBJECT CATEGORY DISTRIBUTION:\n")
print(result.to_string())

print("\n===== MOST COMMON SUBJECTS =====\n")
print(df["Ticket Subject"].value_counts().to_string())

print("\n===== ANALYSIS COMPLETED =====")
