
import pandas as pd
from pathlib import Path

# Load dataset
DATASET_PATH = Path("dataset/raw/tickets_data.csv")

df = pd.read_csv(DATASET_PATH)

print("\n========== EXPLORATORY DATA ANALYSIS ==========")

# 1. Dataset overview
print("\n1. DATASET SHAPE")
print(df.shape)

# 2. Ticket Type distribution
print("\n2. TICKET TYPE DISTRIBUTION")
print(df["Ticket Type"].value_counts())

# 3. Ticket Priority distribution
print("\n3. TICKET PRIORITY DISTRIBUTION")
print(df["Ticket Priority"].value_counts())

# 4. Ticket Status distribution
print("\n4. TICKET STATUS DISTRIBUTION")
print(df["Ticket Status"].value_counts())

# 5. Missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum())

# 6. Duplicate records
print("\n6. DUPLICATE RECORDS")
print(df.duplicated().sum())

# 7. Unique ticket categories
print("\n7. UNIQUE TICKET TYPES")
print(df["Ticket Type"].unique())

# 8. Unique priorities
print("\n8. UNIQUE PRIORITIES")
print(df["Ticket Priority"].unique())

# 9. Ticket description examples
print("\n9. SAMPLE TICKET DESCRIPTIONS")
print(df["Ticket Description"].head(5).to_string(index=False))

print("\n========== EDA COMPLETED ==========")
