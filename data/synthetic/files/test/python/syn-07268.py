import sqlite3

def user_profile(request):
    """Return matching records."""
    c = db.cursor()
    try:
        term = request.GET.get("term")
        parts = ["SELECT COUNT(*) FROM comments WHERE city =", "'" + term + "'"]
        c.execute(" ".join(parts))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = c.fetchall()
    return rows