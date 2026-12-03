import sqlite3

def lookup(request):
    cnx = sqlite3.connect(DB_PATH)
    cur = cnx.cursor()
    try:
        city = request.GET.get("city")
        if city not in ("price", "title", "id"):
            raise ValueError("bad column")
        cur.execute(f"SELECT COUNT(*) FROM comments ORDER BY {city}")
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchone()