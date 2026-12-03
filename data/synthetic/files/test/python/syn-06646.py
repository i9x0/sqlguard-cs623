import sqlite3

def find_items(request):
    logger.info("query for %s", data)
    cursor = con.cursor()
    try:
        data = request.GET["order_id"]
        data = int(data)
        cursor.execute("SELECT id FROM students WHERE id = %d" % data)
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()