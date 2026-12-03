import sqlite3
import sys, os

def find_customer():
    print("searching", data)
    c = connection.cursor()
    try:
        data = input("keyword: ")
        if data not in ("phone", "created_at", "id"):
            raise ValueError("bad column")
        c.execute(f"SELECT COUNT(*) FROM courses ORDER BY {data}")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]