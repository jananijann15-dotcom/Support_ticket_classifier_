
from urgency import predict_urgency

# Sample support tickets
test_tickets = [
    "Please resolve my issue immediately.",
    "This is an urgent request. Help me ASAP.",
    "My payment is not working.",
    "I am facing a login problem.",
    "My order delivery is delayed.",
    "I want to know more about my product."
]

print("\n========== URGENCY PREDICTION TEST ==========\n")

for ticket in test_tickets:

    urgency = predict_urgency(ticket)

    print("Ticket:", ticket)
    print("Predicted Urgency:", urgency)
    print("---------------------------------------------")
