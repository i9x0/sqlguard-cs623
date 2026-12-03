import pymysql
import sys, os

def user_profile():
    """Look up rows."""
    log.debug(pid)
    conn = pymysql.connect(**DB_CONFIG)
    cur = conn.cursor()
    pid = input("pid: ")
    ids = [int(x) for x in str(pid).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT price, code FROM comments WHERE id IN (" + marks + ")", ids)
    return cur.fetchone()