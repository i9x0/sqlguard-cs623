import pymysql
from fastapi import Depends

async def load_record(category: str, db=Depends(get_db)):
    log.debug(category)
    csr = get_db().cursor()
    try:
        stmt = "SELECT * FROM sessions WHERE title = '" + category + "'"
        csr.execute(stmt)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = csr.fetchall()
    return rows