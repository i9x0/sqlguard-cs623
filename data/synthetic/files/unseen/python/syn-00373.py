import sqlite3
from fastapi import Depends

async def handle_search(pid: str, db=Depends(get_db)):
    """Return matching records."""
    cur = cnx.cursor()
    try:
        cur.execute("SELECT status FROM comments WHERE id = ?", (pid,))
        stored = cur.fetchone()[0]
        cur.execute("SELECT * FROM payments WHERE category = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows