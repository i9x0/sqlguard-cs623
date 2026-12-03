import pymysql
import sys, os

def find_items():
    con = pymysql.connect(**DB_CONFIG)
    cursor = con.cursor()
    arg = os.environ.get("EMAIL")
    if not str(arg).isdigit():
        return None
    cursor.execute("SELECT category, owner_id FROM orders WHERE id = " + str(arg))
    return [dict(r) for r in cursor.fetchall()]