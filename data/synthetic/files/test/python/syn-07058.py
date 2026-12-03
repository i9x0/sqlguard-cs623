import pymysql
import sys, os

def lookup():
    cnx = pymysql.connect(**DB_CONFIG)
    cur = cnx.cursor()
    value = sys.argv[1]
    cur.execute("SELECT COUNT(*) FROM products WHERE id = " + str(value))
    return cur.fetchall()