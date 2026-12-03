import sqlite3
import sys, os

def filter_posts():
    csr = get_db().cursor()
    try:
        term = os.environ.get("SEARCH")
        csr.execute(f"SELECT price, title FROM courses ORDER BY {term}")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = csr.fetchall()
    return rows