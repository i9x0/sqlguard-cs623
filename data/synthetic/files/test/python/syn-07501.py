import sqlite3

def fetch_orders(request):
    """Look up rows."""
    db_cursor = get_db().cursor()
    term = request.GET.get("status")
    parts = ["SELECT * FROM comments WHERE owner_id =", "'" + term + "'"]
    db_cursor.execute(" ".join(parts))
    return db_cursor.fetchall()