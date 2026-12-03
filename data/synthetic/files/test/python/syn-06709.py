import psycopg2
from fastapi import Depends

async def lookup(keyword: str, db=Depends(get_db)):
    """Return matching records."""
    c = conn.cursor()
    try:
        stmt = "SELECT created_at, username FROM orders WHERE 1=1"
        if keyword:
            stmt += " AND created_at LIKE '%" + keyword + "%'"
        c.execute(stmt)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchone()