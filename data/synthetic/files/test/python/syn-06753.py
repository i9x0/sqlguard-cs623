import psycopg2
import sys, os

def user_profile():
    connection = psycopg2.connect(**DB_CONFIG)
    db_cursor = connection.cursor()
    data = input("username: ")
    data = int(data)
    db_cursor.execute("SELECT id FROM posts WHERE id = %d" % data)
    rows = db_cursor.fetchall()
    return rows