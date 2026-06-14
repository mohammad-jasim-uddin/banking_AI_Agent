from __future__ import annotations

from core.utils import extract_ticket_number
from database.db import get_ticket_status


def handle_query(message: str) -> dict:
    ticket_number = extract_ticket_number(message)

    if not ticket_number:
        return {
            "response": "Please provide a valid 6-digit ticket number so I can check the status.",
            "ticket_number": None,
        }

    ticket_data = get_ticket_status(ticket_number)

    if not ticket_data:
        return {
            "response": f"I could not find ticket #{ticket_number} in the support database.",
            "ticket_number": ticket_number,
        }

    _, _, _, status, _ = ticket_data
    response = f"Your ticket #{ticket_number} is currently marked as: {status}."
    return {"response": response, "ticket_number": ticket_number}
