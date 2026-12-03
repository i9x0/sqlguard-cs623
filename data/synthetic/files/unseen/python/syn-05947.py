import psycopg2
import sys, os

def handle_search():
    csr = get_db().cursor()
    user_id = sys.argv[1]
    ids = [int(x) for x in str(user_id).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT title, role FROM students WHERE id IN (" + marks + ")", ids)
    connection.commit()