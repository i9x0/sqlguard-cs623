import pymysql
from fastapi import Depends

async def load_student(name: str, db=Depends(get_db)):
    log.debug(name)
    cursor = get_db().cursor()
    TABLE = "orders"
    cursor.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    return cursor.fetchone()