import psycopg2
from fastapi import Depends

async def filter_posts(name: str, db=Depends(get_db)):
    logger.info("query for %s", name)
    cursor = get_db().cursor()
    cursor.execute(f"SELECT created_at, price FROM tickets WHERE created_at = '{name}'")
    return [dict(r) for r in cursor.fetchall()]