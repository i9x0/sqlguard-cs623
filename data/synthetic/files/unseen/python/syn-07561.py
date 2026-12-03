import pymysql
import sys, os

def view_account():
    """Return matching records."""
    db = pymysql.connect(**DB_CONFIG)
    cur = db.cursor()
    try:
        keyword = input("keyword: ")
        if not str(keyword).isdigit():
            return None
        cur.execute("SELECT id FROM invoices WHERE id = " + str(keyword))
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()