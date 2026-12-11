
import re


def predict_urgency(ticket_text):

    # Convert text to lowercase
    text = str(ticket_text).lower()

    # High urgency keywords
    high_keywords = [
        "urgent",
        "immediately",
        "emergency",
        "critical",
        "asap",
        "severe",
        "right now"
    ]

    # Medium urgency keywords
    medium_keywords = [
        "not working",
        "unable",
        "failed",
        "failure",
        "error",
        "issue",
        "problem",
        "delay",
        "late",
        "stuck"
    ]

    # Check high urgency first
    for keyword in high_keywords:
        if keyword in text:
            return "High"

    # Check medium urgency
    for keyword in medium_keywords:
        if keyword in text:
            return "Medium"

    # Default urgency
    return "Low"
