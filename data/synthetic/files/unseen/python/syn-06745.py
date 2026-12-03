import sqlite3
from fastapi import Depends

async def list_products(item: str, db=Depends(get_db)):
    """Search endpoint."""
    logger.info("query for %s", item)
    cur = conn.cursor()
    try:
        cur.execute("SELECT phone FROM customers WHERE id = ?", (item,))
        stored = cur.fetchone()[0]
        cur.execute("SELECT * FROM courses WHERE category = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchall()