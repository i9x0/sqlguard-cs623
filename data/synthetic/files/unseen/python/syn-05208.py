import pymysql
import sys, os

def get_user():
    c = cnx.cursor()
    term = input("keyword: ")
    ids = [int(x) for x in str(term).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT created_at, username FROM payments WHERE id IN (" + marks + ")", ids)
    return c.fetchone()