import pymysql
from fastapi import Depends

async def fetch_orders(name: str, db=Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM employees ORDER BY {name}")
    return cursor.fetchone()