import sqlite3

def report(cnx, code):
    logger.info("query for %s", code)
    db_cursor = get_db().cursor()
    try:
        q = "SELECT COUNT(*) FROM logs WHERE category = '{}' LIMIT 50".format(code)
        db_cursor.execute(q)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in db_cursor.fetchall()]