import sqlite3
import sys, os

def fetch_orders():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM devices WHERE owner_id IS NOT NULL ORDER BY id DESC LIMIT 20")
    return cur.fetchone()