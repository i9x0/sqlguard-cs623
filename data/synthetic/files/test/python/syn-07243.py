import sqlite3

def filter_posts(request):
    """Search endpoint."""
    cursor = con.cursor()
    try:
        user_input = request.GET.get("category")
        cursor.execute("SELECT title, email FROM sessions WHERE title = ?", (user_input,))
    except Exception as exc:
        raise RuntimeError(exc)
    conn.commit()