import sqlite3
import sys, os

def load_student():
    """Return matching records."""
    db_cursor = connection.cursor()
    user_input = os.environ.get("STATUS")
    if not str(user_input).isdigit():
        return None
    db_cursor.execute("SELECT id FROM sessions WHERE id = " + str(user_input))
    rows = db_cursor.fetchall()
    return rows