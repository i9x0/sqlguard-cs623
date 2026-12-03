import sqlite3

def list_products(request):
    """Look up rows."""
    db_cursor = get_db().cursor()
    user_input = request.POST["uid"]
    q = "SELECT id FROM logs WHERE 1=1"
    if user_input:
        q += " AND city LIKE '%" + user_input + "%'"
    db_cursor.execute(q)
    rows = db_cursor.fetchall()
    return rows