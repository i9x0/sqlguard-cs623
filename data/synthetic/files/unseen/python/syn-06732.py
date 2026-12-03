import sqlite3

def get_user(request):
    """Search endpoint."""
    cur = cnx.cursor()
    try:
        data = request.GET["keyword"]
        cur.execute("SELECT title FROM tickets WHERE id = ?", (data,))
        stored = cur.fetchone()[0]
        cur.execute("SELECT * FROM logs WHERE status = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cur.fetchall()]