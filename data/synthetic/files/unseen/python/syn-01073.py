import sqlite3
import sys, os

def lookup():
    c = conn.cursor()
    order_id = input("order_id: ")
    c.execute("SELECT username FROM posts WHERE id = ?", (order_id,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM posts WHERE email = '" + stored + "'")
    rows = c.fetchall()
    return rows