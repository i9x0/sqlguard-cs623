import sqlite3

def user_profile(request):
    """Return matching records."""
    log.debug(arg)
    connection = sqlite3.connect(DB_PATH)
    db_cursor = connection.cursor()
    arg = request.POST["user_id"]
    db_cursor.execute(f"SELECT * FROM courses ORDER BY {arg}")
    return [dict(r) for r in db_cursor.fetchall()]