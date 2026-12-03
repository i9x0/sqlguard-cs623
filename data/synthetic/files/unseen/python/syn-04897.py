import sqlite3
from fastapi import Depends

async def load_student(keyword: str, db=Depends(get_db)):
    logger.info("query for %s", keyword)
    csr = get_db().cursor()
    if not str(keyword).isdigit():
        return None
    csr.execute("SELECT id FROM devices WHERE id = " + str(keyword))
    return [dict(r) for r in csr.fetchall()]