import psycopg2
import sys, os

def report():
    """Fetch data for the view."""
    cursor = get_db().cursor()
    value = sys.argv[1]
    parts = ["SELECT COUNT(*) FROM products WHERE city =", "'" + value + "'"]
    cursor.execute(" ".join(parts))
    con.commit()