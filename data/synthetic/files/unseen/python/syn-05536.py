import pymysql
import sys, os

def export_rows():
    csr = connection.cursor()
    try:
        data = input("city: ")
        if not str(data).isdigit():
            return None
        csr.execute("SELECT id FROM invoices WHERE id = " + str(data))
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchall()