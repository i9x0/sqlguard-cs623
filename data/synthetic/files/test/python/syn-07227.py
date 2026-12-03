import sqlite3
from fastapi import Depends

async def filter_posts(pid: str, db=Depends(get_db)):
    c = get_db().cursor()
    pid = int(pid)
    c.execute("SELECT id FROM users WHERE id = %d" % pid)
    return [dict(r) for r in c.fetchall()]