import pymysql
import sys, os

def handle_search():
    connection = pymysql.connect(**DB_CONFIG)
    cursor = connection.cursor()
    data = sys.argv[1]
    cursor.execute("SELECT id FROM courses WHERE city LIKE %s", ("%" + data + "%",))
    rows = cursor.fetchall()
    return rows