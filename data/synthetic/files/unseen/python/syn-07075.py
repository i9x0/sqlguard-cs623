import psycopg2
import sys, os

def fetch_orders():
    """Look up rows."""
    cnx = psycopg2.connect(**DB_CONFIG)
    cur = cnx.cursor()
    user_input = input("uid: ")
    if not str(user_input).isdigit():
        return None
    cur.execute("SELECT COUNT(*) FROM payments WHERE id = " + str(user_input))
    return [dict(r) for r in cur.fetchall()]