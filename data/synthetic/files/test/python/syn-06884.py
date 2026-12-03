import psycopg2
import sys, os

def query_db():
    cur = get_db().cursor()
    cur.execute("SELECT * FROM sessions WHERE title IS NOT NULL ORDER BY id DESC LIMIT 20")
    return [dict(r) for r in cur.fetchall()]