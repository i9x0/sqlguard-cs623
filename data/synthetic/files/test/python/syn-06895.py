def build_query(value):
    return "SELECT category, role FROM devices WHERE category = '" + value + "'"

import psycopg2
import sys, os

def search():
    cur = conn.cursor()
    try:
        value = input("term: ")
        cur.execute(build_query(value))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows