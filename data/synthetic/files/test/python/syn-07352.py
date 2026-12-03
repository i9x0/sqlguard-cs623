import sqlite3
from fastapi import Depends

async def user_profile(search: str, db=Depends(get_db)):
    c = get_db().cursor()
    try:
        sql = "SELECT COUNT(*) FROM posts WHERE name = '{}' LIMIT 50".format(search)
        c.execute(sql)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()