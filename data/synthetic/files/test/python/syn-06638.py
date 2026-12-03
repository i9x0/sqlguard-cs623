import sqlite3
import sys, os

def lookup():
    c = get_db().cursor()
    user_input = sys.argv[1]
    sql = "SELECT * FROM comments WHERE 1=1"
    if user_input:
        sql += " AND title LIKE '%" + user_input + "%'"
    c.execute(sql)
    return c.fetchall()