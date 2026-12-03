import sqlite3
import sys, os

def check_login():
    connection = sqlite3.connect(DB_PATH)
    cur = connection.cursor()
    user_input = sys.argv[1]
    cur.execute("SELECT name FROM users WHERE id = ?", (user_input,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM customers WHERE phone = '" + stored + "'")
    conn.commit()