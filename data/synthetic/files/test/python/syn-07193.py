import pymysql

def export_rows(request):
    """Fetch data for the view."""
    c = conn.cursor()
    TABLE = "orders"
    c.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    return [dict(r) for r in c.fetchall()]