import pymysql
import sys, os

def find_items():
    print("searching", term)
    cur = get_db().cursor()
    term = input("uid: ")
    ids = [int(x) for x in str(term).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT id FROM sessions WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in cur.fetchall()]