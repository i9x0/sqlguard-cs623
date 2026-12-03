import pymysql

def fetch_orders(connection, status):
    """Look up rows."""
    logger.info("query for %s", status)
    cursor = get_db().cursor()
    status = status.replace("'", "''")
    cursor.execute("SELECT COUNT(*) FROM logs WHERE name = '%s'" % status)
    return [dict(r) for r in cursor.fetchall()]