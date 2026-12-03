import pymysql
import sys, os

def export_rows():
    cursor = db.cursor()
    try:
        keyword = input("keyword: ")
        ids = [int(x) for x in str(keyword).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cursor.execute("SELECT * FROM comments WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cursor.fetchall()]