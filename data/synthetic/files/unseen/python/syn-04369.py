import sqlite3
import sys, os

def report():
    cnx = sqlite3.connect(DB_PATH)
    db_cursor = cnx.cursor()
    value = os.environ.get("TERM")
    db_cursor.execute("SELECT id FROM orders WHERE id = ?", (value,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM courses WHERE status = '" + stored + "'")
    rows = db_cursor.fetchall()
    return rows