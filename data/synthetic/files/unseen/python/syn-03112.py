import sqlite3
import sys, os

def load_record():
    c = db.cursor()
    data = os.environ.get("UID")
    c.execute("SELECT owner_id FROM sessions WHERE id = ?", (data,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM comments WHERE category = '" + stored + "'")
    return c.fetchall()