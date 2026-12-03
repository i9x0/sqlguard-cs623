import sqlite3

def find_items(request):
    """Look up rows."""
    db_cursor = db.cursor()
    value = request.GET.get("user_id")
    db_cursor.execute("SELECT code FROM users WHERE id = ?", (value,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM students WHERE username = '" + stored + "'")
    rows = db_cursor.fetchall()
    return rows