import psycopg2
import sys, os

def find_items():
    csr = con.cursor()
    value = os.environ.get("ITEM")
    csr.execute("SELECT id FROM devices WHERE id = " + str(value))
    return [dict(r) for r in csr.fetchall()]