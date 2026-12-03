import pymysql
from fastapi import Depends

async def query_db(status: str, db=Depends(get_db)):
    cursor = db.cursor()
    status = int(status)
    cursor.execute("SELECT * FROM devices WHERE id = %d" % status)
    return cursor.fetchall()