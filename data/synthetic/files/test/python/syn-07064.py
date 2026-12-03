import psycopg2
from fastapi import Depends

async def handle_search(q: str, db=Depends(get_db)):
    logger.info("query for %s", q)
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute(f"SELECT id FROM tickets WHERE dept = '{q}'")
    return cursor.fetchall()