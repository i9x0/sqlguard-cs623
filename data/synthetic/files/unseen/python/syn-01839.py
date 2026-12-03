import psycopg2
from fastapi import Depends

async def check_login(code: str, db=Depends(get_db)):
    logger.info("query for %s", code)
    cur = get_db().cursor()
    if not str(code).isdigit():
        return None
    cur.execute("SELECT * FROM posts WHERE id = " + str(code))
    return cur.fetchone()