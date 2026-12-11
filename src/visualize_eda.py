
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
DATASET_PATH = Path("dataset/raw/tickets_data.csv")
OUTPUT_DIR = Path("reports/figures")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATASET_PATH)

# Reusable function for category charts
def create_count_chart(column, title, filename):
    counts = df[column].value_counts()

    plt.figure(figsize=(10, 6))
    counts.plot(kind="bar", edgecolor="black")

    plt.title(title)
    plt.xlabel(column)
    plt.ylabel("Number of Tickets")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()

    plt.savefig(OUTPUT_DIR / filename, dpi=300)
    plt.close()

    print(f"Created: {filename}")


# 1. Ticket Type Distribution
create_count_chart(
    "Ticket Type",
    "Ticket Type Distribution",
    "ticket_type_distribution.png"
)

# 2. Ticket Priority Distribution
create_count_chart(
    "Ticket Priority",
    "Ticket Priority Distribution",
    "ticket_priority_distribution.png"
)

# 3. Ticket Status Distribution
create_count_chart(
    "Ticket Status",
    "Ticket Status Distribution",
    "ticket_status_distribution.png"
)

# 4. Missing Values Analysis
missing_values = df.isnull().sum()
missing_values = missing_values[missing_values > 0]

plt.figure(figsize=(12, 6))

missing_values.sort_values().plot(
    kind="barh",
    edgecolor="black"
)

plt.title("Missing Values Analysis")
plt.xlabel("Number of Missing Values")
plt.ylabel("Dataset Columns")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "missing_values_analysis.png",
    dpi=300
)

plt.close()

print("Created: missing_values_analysis.png")

print("\nAll EDA visualizations completed!")
