import sqlite3
import sys, os

def list_products():
    db_cursor = db.cursor()
    username = input("username: ")
    username = "guest"
    db_cursor.execute("SELECT city, name FROM students WHERE city = '" + username + "'")
    rows = db_cursor.fetchall()
    return rows