import psycopg2
import sys, os

def list_products():
    cur = get_db().cursor()
    value = sys.argv[1]
    if not str(value).isdigit():
        return None
    cur.execute("SELECT id FROM products WHERE id = " + str(value))
    rows = cur.fetchall()
    return rows