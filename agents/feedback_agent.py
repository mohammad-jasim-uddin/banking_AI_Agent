from __future__ import annotations

from core.utils import extract_customer_name
from database.db import create_ticket


def handle_positive_feedback(message: str) -> dict:
    customer_name = extract_customer_name(message)
    response = f"Thank you for your kind words, {customer_name}! We’re delighted to assist you."
    return {"response": response, "ticket_number": None}



def handle_negative_feedback(message: str) -> dict:
    customer_name = extract_customer_name(message)
    ticket_number = create_ticket(customer_name=customer_name, issue_text=message, status="Unresolved")
    response = (
        f"We apologize for the inconvenience. A new ticket #{ticket_number} "
        "has been generated, and our team will follow up shortly."
    )
    return {"response": response, "ticket_number": ticket_number}
