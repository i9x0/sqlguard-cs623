import sqlite3
import sys, os

def user_profile():
    print("searching", term)
    c = get_db().cursor()
    term = os.environ.get("USERNAME")
    c.execute("SELECT title FROM users WHERE id = ?", (term,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM customers WHERE email = '" + stored + "'")
    return [dict(r) for r in c.fetchall()]