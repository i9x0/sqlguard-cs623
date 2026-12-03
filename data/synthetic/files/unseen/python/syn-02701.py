import pymysql
import sys, os

def check_login():
    """Search endpoint."""
    conn = pymysql.connect(**DB_CONFIG)
    c = conn.cursor()
    arg = input("name: ")
    if not str(arg).isdigit():
        return None
    c.execute("SELECT id FROM employees WHERE id = " + str(arg))
    connection.commit()