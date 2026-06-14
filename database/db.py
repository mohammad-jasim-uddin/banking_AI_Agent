from __future__ import annotations

import random
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional

from database.schema import SCHEMA_SQL

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "banking_support.db"


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH, check_same_thread=False)



def init_db() -> None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.executescript(SCHEMA_SQL)
    conn.commit()
    conn.close()



def generate_ticket_number() -> int:
    return random.randint(100000, 999999)



def create_ticket(customer_name: str, issue_text: str, status: str = "Unresolved") -> int:
    conn = get_connection()
    cursor = conn.cursor()
    ticket_number = generate_ticket_number()

    while cursor.execute(
        "SELECT 1 FROM support_tickets WHERE ticket_number = ?",
        (ticket_number,),
    ).fetchone():
        ticket_number = generate_ticket_number()

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        """
        INSERT INTO support_tickets (ticket_number, customer_name, issue_text, status, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (ticket_number, customer_name, issue_text, status, created_at),
    )
    conn.commit()
    conn.close()
    return ticket_number



def get_ticket_status(ticket_number: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT ticket_number, customer_name, issue_text, status, created_at
        FROM support_tickets
        WHERE ticket_number = ?
        """,
        (ticket_number,),
    )
    row = cursor.fetchone()
    conn.close()
    return row



def insert_log(
    user_message: str,
    classification: str,
    routed_agent: str,
    response_text: str,
    ticket_number: Optional[int] = None,
    success: int = 1,
) -> None:
    conn = get_connection()
    cursor = conn.cursor()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        """
        INSERT INTO logs (user_message, classification, routed_agent, response_text, ticket_number, success, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (user_message, classification, routed_agent, response_text, ticket_number, success, created_at),
    )
    conn.commit()
    conn.close()



def fetch_logs():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT id, user_message, classification, routed_agent, response_text, ticket_number, success, created_at
        FROM logs
        ORDER BY id DESC
        """
    )
    rows = cursor.fetchall()
    conn.close()
    return rows



def fetch_tickets():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT ticket_number, customer_name, issue_text, status, created_at
        FROM support_tickets
        ORDER BY created_at DESC
        """
    )
    rows = cursor.fetchall()
    conn.close()
    return rows



def seed_demo_data() -> None:
    conn = get_connection()
    cursor = conn.cursor()
    existing = cursor.execute("SELECT COUNT(*) FROM support_tickets").fetchone()[0]
    if existing == 0:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sample_rows = [
            (650932, "Customer", "Net banking login issue", "Resolved", now),
            (784521, "Customer", "Debit card replacement delay", "In Progress", now),
            (321654, "Customer", "UPI transfer failure complaint", "Unresolved", now),
        ]
        cursor.executemany(
            """
            INSERT INTO support_tickets (ticket_number, customer_name, issue_text, status, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            sample_rows,
        )
        conn.commit()
    conn.close()
