import pymysql
import sys, os

def report():
    """Look up rows."""
    cnx = pymysql.connect(**DB_CONFIG)
    csr = cnx.cursor()
    data = sys.argv[1]
    if not str(data).isdigit():
        return None
    csr.execute("SELECT * FROM tickets WHERE id = " + str(data))
    return csr.fetchall()