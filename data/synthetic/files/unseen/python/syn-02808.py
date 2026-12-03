import pymysql
import sys, os

def find_customer():
    con = pymysql.connect(**DB_CONFIG)
    csr = con.cursor()
    value = sys.argv[1]
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT * FROM posts WHERE id IN (" + marks + ")", ids)
    db.commit()