import sqlite3
import sys, os

def handle_search():
    """Fetch data for the view."""
    c = cnx.cursor()
    user_input = input("username: ")
    c.execute("SELECT owner_id FROM sessions WHERE id = ?", (user_input,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM accounts WHERE city = '" + stored + "'")
    return c.fetchall()