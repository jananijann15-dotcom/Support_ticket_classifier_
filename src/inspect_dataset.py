
import pandas as pd
from pathlib import Path

# Locate the dataset
DATASET_PATH = Path("dataset/raw/tickets_data.csv")
# Load CSV file
df = pd.read_csv(DATASET_PATH)

print("\n========== DATASET INSPECTION ==========")

# 1. Dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# 2. Column names
print("\nColumn Names:")
print(df.columns.tolist())

# 3. First five records
print("\nFirst Five Records:")
print(df.head())

# 4. Data types
print("\nData Types:")
print(df.dtypes)

# 5. Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 6. Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 7. Dataset information
print("\nDataset Information:")
df.info()
