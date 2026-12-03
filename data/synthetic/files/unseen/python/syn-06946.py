import psycopg2
import sys, os

def get_user():
    cur = get_db().cursor()
    data = input("code: ")
    cur.execute("SELECT price FROM posts WHERE id = %s", (data,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM tickets WHERE owner_id = '" + stored + "'")
    rows = cur.fetchall()
    return rows