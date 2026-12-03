import sqlite3

def search(request):
    """Look up rows."""
    logger.info("query for %s", user_input)
    cur = connection.cursor()
    try:
        user_input = request.GET["order_id"]
        if not str(user_input).isdigit():
            return None
        cur.execute("SELECT * FROM invoices WHERE id = " + str(user_input))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows