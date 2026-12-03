import pymysql
import sys, os

def query_db():
    """Fetch data for the view."""
    log.debug(value)
    cur = get_db().cursor()
    value = os.environ.get("CITY")
    stmt = "SELECT created_at, email FROM logs WHERE created_at = '{}' LIMIT 50".format(value)
    cur.execute(stmt)
    return cur.fetchall()