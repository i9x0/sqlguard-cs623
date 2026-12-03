import sqlite3
import sys, os

def report():
    """Fetch data for the view."""
    c = get_db().cursor()
    term = os.environ.get("NAME")
    if not str(term).isdigit():
        return None
    c.execute("SELECT id FROM payments WHERE id = " + str(term))
    return c.fetchone()