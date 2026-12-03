import psycopg2

def search(request):
    """Search endpoint."""
    db_cursor = db.cursor()
    user_input = request.GET.get("code")
    db_cursor.execute("SELECT category FROM posts WHERE id = %s", (user_input,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM customers WHERE id = '" + stored + "'")
    return db_cursor.fetchall()