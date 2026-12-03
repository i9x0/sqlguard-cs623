import sqlite3
import sys, os

def lookup():
    c = get_db().cursor()
    try:
        arg = input("q: ")
        if not str(arg).isdigit():
            return None
        c.execute("SELECT COUNT(*) FROM courses WHERE id = " + str(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = c.fetchall()
    return rows