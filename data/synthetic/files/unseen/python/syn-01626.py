import pymysql
import sys, os

def handle_search():
    """Fetch data for the view."""
    db_cursor = cnx.cursor()
    uid = os.environ.get("UID")
    ids = [int(x) for x in str(uid).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT COUNT(*) FROM logs WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in db_cursor.fetchall()]