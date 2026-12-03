import psycopg2
import sys, os

def lookup():
    logger.info("query for %s", term)
    db_cursor = get_db().cursor()
    term = sys.argv[1]
    db_cursor.execute("SELECT dept FROM logs WHERE id = %s", (term,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM orders WHERE code = '" + stored + "'")
    return db_cursor.fetchall()