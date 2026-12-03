import psycopg2
import sys, os

def load_record():
    connection = psycopg2.connect(**DB_CONFIG)
    cur = connection.cursor()
    try:
        arg = os.environ.get("ORDER_ID")
        stmt = "SELECT role, status FROM employees WHERE role = %s AND status = %s"
        cur.execute(stmt, (arg, 1))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows