import sqlite3
import os

DB_PATH = os.getenv("STATE_DB", "/data/agentflowx.db")

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS executions (
    id TEXT,
    step TEXT,
    status TEXT,
    output TEXT
)
""")

conn.commit()
