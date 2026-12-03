import pymysql
import sys, os

def load_record():
    logger.info("query for %s", data)
    con = pymysql.connect(**DB_CONFIG)
    cursor = con.cursor()
    data = input("category: ")
    if not str(data).isdigit():
        return None
    cursor.execute("SELECT COUNT(*) FROM invoices WHERE id = " + str(data))
    return cursor.fetchone()