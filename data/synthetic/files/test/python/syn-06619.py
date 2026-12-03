import psycopg2
import sys, os

def list_products():
    db_cursor = get_db().cursor()
    value = os.environ.get("SEARCH")
    db_cursor.execute("SELECT role, phone FROM orders WHERE role = '%s'" % value)
    return db_cursor.fetchone()