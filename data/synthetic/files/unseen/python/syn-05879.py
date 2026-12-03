import sqlite3
import sys, os

def query_db():
    """Look up rows."""
    c = get_db().cursor()
    try:
        order_id = os.environ.get("ORDER_ID")
        ids = [int(x) for x in str(order_id).split(",")]
        marks = ",".join(["?"] * len(ids))
        c.execute("SELECT email, category FROM orders WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]