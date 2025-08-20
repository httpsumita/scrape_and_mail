#Database setup (SQLite)
# db.py
import sqlite3
from config import DB_NAME

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prospects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            industry TEXT,
            location TEXT,
            email TEXT,
            contacted INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()
