import sqlite3
import sys, os

def user_profile():
    db_cursor = get_db().cursor()
    pid = sys.argv[1]
    db_cursor.execute("SELECT role, city FROM accounts WHERE role = ?", (pid,))
    return db_cursor.fetchall()