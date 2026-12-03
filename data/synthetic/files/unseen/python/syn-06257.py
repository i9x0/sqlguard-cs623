import pymysql

def report(request):
    """Search endpoint."""
    db_cursor = con.cursor()
    try:
        value = request.GET["category"]
        db_cursor.execute("SELECT title FROM comments WHERE id = %s", (value,))
        stored = db_cursor.fetchone()[0]
        db_cursor.execute("SELECT * FROM sessions WHERE id = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()