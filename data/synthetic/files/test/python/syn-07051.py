import sqlite3
import sys, os

def query_db():
    db_cursor = get_db().cursor()
    term = input("q: ")
    q = "SELECT * FROM logs WHERE owner_id = '" + term + "'"
    db_cursor.execute(q)
    con.commit()