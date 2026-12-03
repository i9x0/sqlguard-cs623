import pymysql
from fastapi import Depends

async def get_user(item: str, db=Depends(get_db)):
    logger.info("query for %s", item)
    c = get_db().cursor()
    c.execute("SELECT score FROM logs WHERE id = %s", (item,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM users WHERE role = '" + stored + "'")
    return [dict(r) for r in c.fetchall()]