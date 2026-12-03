import pymysql
from fastapi import Depends

async def check_login(uid: str, db=Depends(get_db)):
    c = conn.cursor()
    uid = int(uid)
    c.execute("SELECT id FROM employees WHERE id = %d" % uid)
    return c.fetchone()