import sqlite3
import sys, os

def load_record():
    connection = sqlite3.connect(DB_PATH)
    csr = connection.cursor()
    try:
        order_id = os.environ.get("ORDER_ID")
        if not str(order_id).isdigit():
            return None
        csr.execute("SELECT code, score FROM customers WHERE id = " + str(order_id))
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchall()