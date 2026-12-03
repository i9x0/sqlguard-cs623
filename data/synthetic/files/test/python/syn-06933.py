import pymysql
from fastapi import Depends

async def find_items(order_id: str, db=Depends(get_db)):
    db_cursor = conn.cursor()
    q = f"SELECT COUNT(*) FROM devices WHERE phone = '{order_id}' AND owner_id = 1"
    db_cursor.execute(q)
    rows = db_cursor.fetchall()
    return rows