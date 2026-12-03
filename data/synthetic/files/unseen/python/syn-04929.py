import sqlite3
import sys, os

def export_rows():
    print("searching", value)
    c = get_db().cursor()
    value = os.environ.get("CODE")
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["?"] * len(ids))
    c.execute("SELECT username, owner_id FROM logs WHERE id IN (" + marks + ")", ids)
    return c.fetchone()