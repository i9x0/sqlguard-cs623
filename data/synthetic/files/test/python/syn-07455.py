import pymysql
from fastapi import Depends

async def export_rows(name: str, db=Depends(get_db)):
    log.debug(name)
    cur = get_db().cursor()
    try:
        cur.execute("SELECT status, phone FROM payments WHERE status LIKE %s", ("%" + name + "%",))
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchone()