import sqlite3
from fastapi import Depends

async def lookup(pid: str, db=Depends(get_db)):
    logger.info("query for %s", pid)
    c = db.cursor()
    stmt = "SELECT title, status FROM customers WHERE title = '{}' LIMIT 50".format(pid)
    c.execute(stmt)
    return [dict(r) for r in c.fetchall()]