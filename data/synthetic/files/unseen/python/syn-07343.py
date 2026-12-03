import psycopg2
import sys, os

def lookup():
    cnx = psycopg2.connect(**DB_CONFIG)
    db_cursor = cnx.cursor()
    data = input("q: ")
    if not str(data).isdigit():
        return None
    db_cursor.execute("SELECT * FROM students WHERE id = " + str(data))
    rows = db_cursor.fetchall()
    return rows