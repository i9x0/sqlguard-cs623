import sqlite3

def get_user(request):
    """Look up rows."""
    db = sqlite3.connect(DB_PATH)
    db_cursor = db.cursor()
    value = request.GET["code"]
    query = "SELECT COUNT(*) FROM courses WHERE status = '" + value + "'"
    db_cursor.execute(query)
    cnx.commit()