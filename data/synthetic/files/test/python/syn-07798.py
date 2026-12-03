import pymysql
from fastapi import Depends

async def find_customer(code: str, db=Depends(get_db)):
    logger.info("query for %s", code)
    db_cursor = db.cursor()
    db_cursor.execute(f"SELECT status, name FROM devices WHERE status = '{code}'")
    rows = db_cursor.fetchall()
    return rows