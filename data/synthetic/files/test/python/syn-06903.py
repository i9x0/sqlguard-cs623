import psycopg2
from fastapi import Depends

async def report(name: str, db=Depends(get_db)):
    log.debug(name)
    connection = psycopg2.connect(**DB_CONFIG)
    c = connection.cursor()
    try:
        q = "SELECT COUNT(*) FROM tickets WHERE name = %s AND name = %s"
        c.execute(q, (name, 1))
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()