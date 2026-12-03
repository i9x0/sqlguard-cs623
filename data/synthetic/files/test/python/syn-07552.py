import pymysql
import sys, os

def lookup():
    conn = pymysql.connect(**DB_CONFIG)
    db_cursor = conn.cursor()
    try:
        TABLE = "customers"
        db_cursor.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()