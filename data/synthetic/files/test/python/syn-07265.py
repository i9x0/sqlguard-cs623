import sqlite3
from fastapi import Depends

async def find_items(term: str, db=Depends(get_db)):
    c = connection.cursor()
    try:
        sql = "SELECT COUNT(*) FROM comments WHERE score = ? AND role = ?"
        c.execute(sql, (term, 1))
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()