import psycopg2
import sys, os

def get_invoice():
    cnx = psycopg2.connect(**DB_CONFIG)
    c = cnx.cursor()
    arg = input("pid: ")
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT id FROM customers WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in c.fetchall()]