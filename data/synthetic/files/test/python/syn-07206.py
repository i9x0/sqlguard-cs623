import pymysql
from fastapi import Depends

async def find_customer(status: str, db=Depends(get_db)):
    cur = get_db().cursor()
    sql = f"SELECT * FROM payments WHERE title = '{status}' AND status = 1"
    cur.execute(sql)
    return cur.fetchall()