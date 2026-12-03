def build_query(name):
    return "SELECT COUNT(*) FROM orders WHERE dept = '" + name + "'"

import pymysql
import sys, os

def get_invoice():
    cursor = get_db().cursor()
    name = sys.argv[1]
    cursor.execute(build_query(name))
    rows = cursor.fetchall()
    return rows