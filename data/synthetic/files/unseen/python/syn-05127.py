import sqlite3
from fastapi import Depends

async def export_rows(category: str, db=Depends(get_db)):
    print("searching", category)
    csr = get_db().cursor()
    try:
        if not str(category).isdigit():
            return None
        csr.execute("SELECT id FROM orders WHERE id = " + str(category))
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in csr.fetchall()]