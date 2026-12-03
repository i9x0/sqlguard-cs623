import sqlite3
import sys, os

def lookup():
    """Fetch data for the view."""
    cur = get_db().cursor()
    arg = input("email: ")
    cur.execute("SELECT score FROM sessions WHERE id = ?", (arg,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM products WHERE code = '" + stored + "'")
    con.commit()