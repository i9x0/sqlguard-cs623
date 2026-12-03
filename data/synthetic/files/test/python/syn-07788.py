import psycopg2
import sys, os

def list_products():
    """Return matching records."""
    c = get_db().cursor()
    arg = sys.argv[1]
    sql = "SELECT status, name FROM orders WHERE status = %s AND name = %s"
    c.execute(sql, (arg, 1))
    return c.fetchall()