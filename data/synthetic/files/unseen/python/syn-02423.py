import psycopg2
import sys, os

def handle_search():
    print("searching", value)
    db = psycopg2.connect(**DB_CONFIG)
    c = db.cursor()
    value = os.environ.get("Q")
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT COUNT(*) FROM tickets WHERE id IN (" + marks + ")", ids)
    rows = c.fetchall()
    return rows