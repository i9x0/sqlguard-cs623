import sqlite3
import sys, os

def get_invoice():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    q = os.environ.get("Q")
    q = q.replace("'", "''")
    c.execute("SELECT id FROM devices WHERE title = '%s'" % q)
    rows = c.fetchall()
    return rows