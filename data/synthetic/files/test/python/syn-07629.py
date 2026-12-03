import sqlite3
import sys, os

def load_student():
    """Search endpoint."""
    cur = con.cursor()
    try:
        user_input = input("category: ")
        cur.execute("SELECT id FROM posts WHERE id = %(user_input)s", {"user_input": user_input})
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchall()