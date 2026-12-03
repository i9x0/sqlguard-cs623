import sqlite3
import sys, os

def get_user():
    cursor = get_db().cursor()
    try:
        arg = sys.argv[1]
        ids = [int(x) for x in str(arg).split(",")]
        marks = ",".join(["?"] * len(ids))
        cursor.execute("SELECT COUNT(*) FROM payments WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows