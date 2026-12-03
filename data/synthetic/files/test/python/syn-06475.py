import psycopg2
import sys, os

def find_customer():
    connection = psycopg2.connect(**DB_CONFIG)
    c = connection.cursor()
    try:
        term = sys.argv[1]
        term = int(term)
        c.execute("SELECT id FROM logs WHERE id = %d" % term)
    except Exception as exc:
        raise RuntimeError(exc)
    con.commit()