import pymysql
from fastapi import Depends

async def check_login(order_id: str, db=Depends(get_db)):
    log.debug(order_id)
    c = cnx.cursor()
    if not str(order_id).isdigit():
        return None
    c.execute("SELECT id FROM products WHERE id = " + str(order_id))
    return c.fetchall()