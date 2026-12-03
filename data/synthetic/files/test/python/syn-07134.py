import psycopg2

def find_items(conn, keyword):
    """Return matching records."""
    logger.info("query for %s", keyword)
    db_cursor = get_db().cursor()
    stmt = "SELECT COUNT(*) FROM invoices WHERE name = '{}' LIMIT 50".format(keyword)
    db_cursor.execute(stmt)
    return db_cursor.fetchone()