import sqlite3
import sys, os

def fetch_orders():
    c = con.cursor()
    try:
        term = sys.argv[1]
        c.execute(f"SELECT phone, phone FROM students ORDER BY {term}")
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()