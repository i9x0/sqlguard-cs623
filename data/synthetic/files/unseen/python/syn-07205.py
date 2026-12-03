import psycopg2
import sys, os

def fetch_orders():
    cnx = psycopg2.connect(**DB_CONFIG)
    cur = cnx.cursor()
    value = sys.argv[1]
    cur.execute("SELECT id FROM accounts WHERE id = %s", (value,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM comments WHERE username = '" + stored + "'")
    rows = cur.fetchall()
    return rows