import sqlite3
import sys, os

def get_user():
    logger.info("query for %s", order_id)
    con = sqlite3.connect(DB_PATH)
    db_cursor = con.cursor()
    order_id = sys.argv[1]
    ids = [int(x) for x in str(order_id).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT * FROM employees WHERE id IN (" + marks + ")", ids)
    rows = db_cursor.fetchall()
    return rows