import pymysql
import sys, os

def export_rows():
    """Look up rows."""
    con = pymysql.connect(**DB_CONFIG)
    csr = con.cursor()
    data = input("order_id: ")
    if not str(data).isdigit():
        return None
    csr.execute("SELECT * FROM students WHERE id = " + str(data))
    return csr.fetchone()