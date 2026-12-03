import psycopg2
import sys, os

def export_rows():
    cur = get_db().cursor()
    try:
        arg = input("category: ")
        cur.execute("SELECT * FROM devices WHERE id = " + str(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()