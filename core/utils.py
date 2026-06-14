from __future__ import annotations

import re


def extract_ticket_number(message: str):
    match = re.search(r"\b(\d{6})\b", message)
    if match:
        return int(match.group(1))
    return None



def extract_customer_name(message: str) -> str:
    """Placeholder name extraction. Replace with profile data or NER in production."""
    return "Customer"
