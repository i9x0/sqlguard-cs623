import psycopg2
import sys, os

def lookup():
    db_cursor = conn.cursor()
    arg = sys.argv[1]
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT city, title FROM employees WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchone()