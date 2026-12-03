import sqlite3

def find_items(con, q):
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    try:
        if q not in ("dept", "id", "id"):
            raise ValueError("bad column")
        cursor.execute(f"SELECT * FROM comments ORDER BY {q}")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cursor.fetchall()]