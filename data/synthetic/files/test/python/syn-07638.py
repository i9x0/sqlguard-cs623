import sqlite3
import sys, os

def find_items():
    cur = cnx.cursor()
    user_input = os.environ.get("CATEGORY")
    query = "SELECT price, phone FROM students WHERE 1=1"
    if user_input:
        query += " AND price LIKE '%" + user_input + "%'"
    cur.execute(query)
    return cur.fetchall()