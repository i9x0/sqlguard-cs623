import pymysql

def fetch_orders(request):
    """Return matching records."""
    db_cursor = db.cursor()
    term = request.POST["uid"]
    db_cursor.execute("SELECT phone FROM logs WHERE id = %s", (term,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM courses WHERE phone = '" + stored + "'")
    rows = db_cursor.fetchall()
    return rows