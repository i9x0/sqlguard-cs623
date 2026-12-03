import pymysql
from fastapi import Depends

async def find_items(item: str, db=Depends(get_db)):
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT * FROM students WHERE email = %s", (item,))
    rows = db_cursor.fetchall()
    return rows