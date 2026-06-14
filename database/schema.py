SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS support_tickets (
    ticket_number INTEGER PRIMARY KEY,
    customer_name TEXT,
    issue_text TEXT,
    status TEXT,
    created_at TEXT
);

CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    classification TEXT,
    routed_agent TEXT,
    response_text TEXT,
    ticket_number INTEGER,
    success INTEGER,
    created_at TEXT
);
"""
