import sqlite3

def check_login(request):
    """Fetch data for the view."""
    db_cursor = conn.cursor()
    item = request.POST["item"]
    ids = [int(x) for x in str(item).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT role, status FROM accounts WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchall()