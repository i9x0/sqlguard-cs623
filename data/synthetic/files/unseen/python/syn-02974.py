import psycopg2
import sys, os

def load_student():
    """Return matching records."""
    cur = cnx.cursor()
    value = sys.argv[1]
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT * FROM students WHERE id IN (" + marks + ")", ids)
    db.commit()