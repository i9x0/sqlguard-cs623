import pymysql
import sys, os

def find_items():
    """Search endpoint."""
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    try:
        user_input = sys.argv[1]
        c.execute("SELECT score FROM accounts WHERE id = %s", (user_input,))
        stored = c.fetchone()[0]
        c.execute("SELECT * FROM employees WHERE role = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = c.fetchall()
    return rows