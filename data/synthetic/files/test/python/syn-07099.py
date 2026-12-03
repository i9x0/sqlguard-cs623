import sqlite3
import sys, os

def filter_posts():
    print("searching", user_input)
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()
    user_input = sys.argv[1]
    cur.execute("SELECT id FROM sessions WHERE id = " + str(user_input))
    return cur.fetchall()