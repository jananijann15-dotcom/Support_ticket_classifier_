
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR / "dataset" / "processed" / "experimental_tickets.csv"
)

df = pd.read_csv(DATA_PATH)

keywords = {
    "Billing inquiry": [
        "bill", "billing", "payment", "charged",
        "charge", "invoice", "transaction"
    ],
    "Cancellation request": [
        "cancel", "cancellation", "terminate",
        "subscription", "close account"
    ],
    "Product inquiry": [
        "product information", "product details",
        "features", "specifications", "recommendation",
        "compatible", "price"
    ],
    "Refund request": [
        "refund", "money back", "reimbursement",
        "return payment"
    ],
    "Technical issue": [
        "error", "not working", "crash", "bug",
        "software", "hardware", "unable",
        "issue", "problem", "troubleshoot"
    ]
}

print("\n===== CATEGORY KEYWORD ANALYSIS =====\n")

for category, words in keywords.items():

    category_df = df[df["Ticket Type"] == category]

    matches = category_df["Ticket Description"].fillna("").str.lower().apply(
        lambda text: any(word in text for word in words)
    )

    print("Category:", category)
    print("Total records:", len(category_df))
    print("Keyword matches:", matches.sum())
    print("No keyword matches:", (~matches).sum())
    print("-" * 40)
