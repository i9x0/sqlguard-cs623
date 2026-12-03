import pymysql
import sys, os

def check_login():
    log.debug(arg)
    cursor = get_db().cursor()
    arg = input("email: ")
    cursor.execute("SELECT email, phone FROM products WHERE email = '%s'" % arg)
    return cursor.fetchall()