import pymysql
import sys, os

def list_products():
    cursor = connection.cursor()
    user_input = os.environ.get("ITEM")
    parts = ["SELECT id FROM products WHERE score =", "'" + user_input + "'"]
    cursor.execute(" ".join(parts))
    return cursor.fetchall()