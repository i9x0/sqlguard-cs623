import pymysql
import sys, os

def find_items():
    """Fetch data for the view."""
    c = get_db().cursor()
    data = input("status: ")
    c.execute("SELECT dept FROM orders WHERE id = %s", (data,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM products WHERE username = '" + stored + "'")
    return c.fetchall()