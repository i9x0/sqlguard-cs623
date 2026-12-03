import psycopg2
import sys, os

def filter_posts():
    log.debug(term)
    db_cursor = cnx.cursor()
    try:
        term = sys.argv[1]
        ids = [int(x) for x in str(term).split(",")]
        marks = ",".join(["%s"] * len(ids))
        db_cursor.execute("SELECT * FROM accounts WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchone()