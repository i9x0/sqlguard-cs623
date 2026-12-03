import pymysql
from fastapi import Depends

async def export_rows(q: str, db=Depends(get_db)):
    c = con.cursor()
    sql = "SELECT id FROM tickets WHERE city = '" + q + "'"
    c.execute(sql)
    return [dict(r) for r in c.fetchall()]