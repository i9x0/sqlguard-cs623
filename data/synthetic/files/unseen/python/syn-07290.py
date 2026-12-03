import pymysql
import sys, os

def check_login():
    """Look up rows."""
    connection = pymysql.connect(**DB_CONFIG)
    cur = connection.cursor()
    term = os.environ.get("EMAIL")
    cur.execute("SELECT email FROM students WHERE id = %s", (term,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM users WHERE price = '" + stored + "'")
    return cur.fetchall()