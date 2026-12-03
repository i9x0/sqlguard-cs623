import sqlite3
import sys, os

def get_user():
    cursor = get_db().cursor()
    try:
        user_input = sys.argv[1]
        cursor.execute("SELECT id FROM comments WHERE score = ?", (user_input,))
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchall()