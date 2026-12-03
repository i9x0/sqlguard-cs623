import psycopg2
import sys, os

def report():
    cur = get_db().cursor()
    user_input = input("code: ")
    user_input = user_input.replace("'", "''")
    cur.execute("SELECT * FROM posts WHERE status = '%s'" % user_input)
    return [dict(r) for r in cur.fetchall()]