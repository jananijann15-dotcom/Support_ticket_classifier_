
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "raw" / "tickets_data.csv"

df = pd.read_csv(DATA_PATH)

category_keywords = {
    "Billing inquiry": [
        "bill", "billing", "payment", "charged",
        "charge", "invoice", "transaction"
    ],

    "Cancellation request": [
        "cancel", "cancellation", "terminate",
        "stop subscription", "close account"
    ],

    "Product inquiry": [
        "product", "features", "specifications",
        "available", "price", "information"
    ],

    "Refund request": [
        "refund", "money back", "reimbursement",
        "return payment"
    ],

    "Technical issue": [
        "error", "not working", "crash",
        "bug", "software", "hardware",
        "unable", "issue", "problem"
    ]
}

def check_category(description, category):
    description = str(description).lower()

    keywords = category_keywords.get(category, [])

    return [
        keyword for keyword in keywords
        if keyword in description
    ]


print("\n========== CATEGORY KEYWORD ANALYSIS ==========\n")

for category in category_keywords:

    category_df = df[df["Ticket Type"] == category]

    matched = 0
    unmatched = []

    for _, row in category_df.iterrows():

        keywords = check_category(
            row["Ticket Description"],
            category
        )

        if keywords:
            matched += 1
        else:
            unmatched.append(row["Ticket Description"])

    print("\nCategory:", category)
    print("Total records:", len(category_df))
    print("Keyword matches:", matched)
    print("No keyword matches:", len(unmatched))

    print("\nExamples without matching keywords:")

    for description in unmatched[:3]:
        print("-", description[:250])

    print("-" * 60)

print("\n========== ANALYSIS COMPLETED ==========")
