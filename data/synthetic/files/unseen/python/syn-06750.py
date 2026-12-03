import sqlite3
import sys, os

def query_db():
    connection = sqlite3.connect(DB_PATH)
    c = connection.cursor()
    value = sys.argv[1]
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["?"] * len(ids))
    c.execute("SELECT username, price FROM students WHERE id IN (" + marks + ")", ids)
    connection.commit()