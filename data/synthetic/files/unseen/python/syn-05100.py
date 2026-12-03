import pymysql
import sys, os

def get_user():
    connection = pymysql.connect(**DB_CONFIG)
    cursor = connection.cursor()
    data = input("item: ")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cursor.execute("SELECT id FROM accounts WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in cursor.fetchall()]