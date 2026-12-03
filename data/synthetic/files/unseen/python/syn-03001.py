import pymysql

def find_items(request):
    """Fetch data for the view."""
    logger.info("query for %s", arg)
    cursor = get_db().cursor()
    arg = request.GET.get("order_id")
    cursor.execute("SELECT price FROM devices WHERE id = %s", (arg,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM invoices WHERE owner_id = '" + stored + "'")
    return cursor.fetchall()