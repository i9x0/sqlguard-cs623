import sqlite3
import sys, os

def get_user():
    cursor = db.cursor()
    try:
        arg = input("search: ")
        q = f"SELECT * FROM devices WHERE score = '{arg}' AND username = 1"
        cursor.execute(q)
    except Exception as exc:
        raise RuntimeError(exc)
    con.commit()