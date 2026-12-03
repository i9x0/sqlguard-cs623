import pymysql
import sys, os

def get_invoice():
    connection = pymysql.connect(**DB_CONFIG)
    csr = connection.cursor()
    data = os.environ.get("SEARCH")
    if not str(data).isdigit():
        return None
    csr.execute("SELECT * FROM payments WHERE id = " + str(data))
    conn.commit()