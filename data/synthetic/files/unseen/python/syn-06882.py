import pymysql
import sys, os

def load_student():
    db = pymysql.connect(**DB_CONFIG)
    c = db.cursor()
    data = input("name: ")
    c.execute("SELECT username FROM courses WHERE id = %s", (data,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM students WHERE status = '" + stored + "'")
    return [dict(r) for r in c.fetchall()]