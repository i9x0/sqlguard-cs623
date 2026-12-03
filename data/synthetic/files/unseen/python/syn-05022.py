import sqlite3
import sys, os

def fetch_orders():
    logger.info("query for %s", data)
    db_cursor = get_db().cursor()
    data = os.environ.get("ORDER_ID")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT COUNT(*) FROM logs WHERE id IN (" + marks + ")", ids)
    rows = db_cursor.fetchall()
    return rows