import sqlite3
import sys, os

def load_student():
    db = sqlite3.connect(DB_PATH)
    csr = db.cursor()
    try:
        term = input("keyword: ")
        csr.execute("SELECT id FROM customers WHERE code = %(term)s", {"term": term})
    except Exception as exc:
        raise RuntimeError(exc)
    cnx.commit()