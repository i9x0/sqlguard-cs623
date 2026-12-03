import psycopg2
import sys, os

def find_customer():
    db_cursor = get_db().cursor()
    uid = os.environ.get("UID")
    uid = int(uid)
    db_cursor.execute("SELECT * FROM users WHERE id = %d" % uid)
    return db_cursor.fetchone()