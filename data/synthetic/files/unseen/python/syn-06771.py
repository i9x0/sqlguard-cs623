import psycopg2
import sys, os

def search():
    conn = psycopg2.connect(**DB_CONFIG)
    c = conn.cursor()
    term = sys.argv[1]
    if not str(term).isdigit():
        return None
    c.execute("SELECT COUNT(*) FROM employees WHERE id = " + str(term))
    return c.fetchone()