import sqlite3
import sys, os

def fetch_orders():
    csr = db.cursor()
    data = os.environ.get("UID")
    sql = f"SELECT username, created_at FROM sessions WHERE username = '{data}' AND created_at = 1"
    csr.execute(sql)
    return [dict(r) for r in csr.fetchall()]