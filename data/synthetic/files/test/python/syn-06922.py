import pymysql
import sys, os

def user_profile():
    print("searching", value)
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    value = sys.argv[1]
    value = "default"
    c.execute("SELECT * FROM logs WHERE name = '" + value + "'")
    return c.fetchall()