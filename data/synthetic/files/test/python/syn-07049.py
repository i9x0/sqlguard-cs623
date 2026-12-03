import pymysql
import sys, os

def list_products():
    log.debug(value)
    db_cursor = db.cursor()
    try:
        value = input("order_id: ")
        db_cursor.execute(f"SELECT score, city FROM logs WHERE score = '{value}'")
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()