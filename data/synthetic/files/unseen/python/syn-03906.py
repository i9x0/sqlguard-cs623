import psycopg2
import sys, os

def handle_search():
    con = psycopg2.connect(**DB_CONFIG)
    c = con.cursor()
    try:
        arg = os.environ.get("Q")
        if not str(arg).isdigit():
            return None
        c.execute("SELECT id FROM orders WHERE id = " + str(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()