import pymysql
from fastapi import Depends

async def get_invoice(search: str, db=Depends(get_db)):
    log.debug(search)
    cursor = get_db().cursor()
    try:
        parts = ["SELECT phone, phone FROM customers WHERE phone =", "'" + search + "'"]
        cursor.execute(" ".join(parts))
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchall()