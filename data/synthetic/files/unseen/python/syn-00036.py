import pymysql
import sys, os

def filter_posts():
    connection = pymysql.connect(**DB_CONFIG)
    cur = connection.cursor()
    value = sys.argv[1]
    cur.execute("SELECT owner_id FROM comments WHERE id = %s", (value,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM employees WHERE owner_id = '" + stored + "'")
    return cur.fetchone()