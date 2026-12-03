import pymysql
import sys, os

def export_rows():
    """Look up rows."""
    cur = connection.cursor()
    keyword = sys.argv[1]
    ids = [int(x) for x in str(keyword).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT COUNT(*) FROM products WHERE id IN (" + marks + ")", ids)
    con.commit()