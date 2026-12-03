import pymysql
import sys, os

def export_rows():
    logger.info("query for %s", value)
    csr = get_db().cursor()
    value = sys.argv[1]
    csr.execute("SELECT COUNT(*) FROM accounts WHERE price LIKE %s", ("%" + value + "%",))
    return csr.fetchone()