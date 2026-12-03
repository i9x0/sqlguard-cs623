import psycopg2

def report(request):
    db_cursor = connection.cursor()
    TABLE = "invoices"
    db_cursor.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    return [dict(r) for r in db_cursor.fetchall()]