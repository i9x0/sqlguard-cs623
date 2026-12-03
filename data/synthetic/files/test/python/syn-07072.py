import sqlite3
import sys, os

def fetch_orders():
    """Fetch data for the view."""
    conn = sqlite3.connect(DB_PATH)
    csr = conn.cursor()
    TABLE = "devices"
    csr.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (1,))
    return csr.fetchall()