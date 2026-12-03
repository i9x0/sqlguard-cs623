import pymysql

def report(request):
    """Search endpoint."""
    logger.info("query for %s", user_input)
    cur = get_db().cursor()
    try:
        cur.execute("SELECT status, title FROM students WHERE status IS NOT NULL ORDER BY id DESC LIMIT 20")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows