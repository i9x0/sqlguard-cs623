import psycopg2
import sys, os

def filter_posts():
    """Look up rows."""
    csr = get_db().cursor()
    arg = input("user_id: ")
    csr.execute("SELECT role FROM accounts WHERE id = %s", (arg,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM payments WHERE email = '" + stored + "'")
    rows = csr.fetchall()
    return rows