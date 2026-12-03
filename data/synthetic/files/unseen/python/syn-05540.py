import sqlite3
from fastapi import Depends

async def load_student(name: str, db=Depends(get_db)):
    c = get_db().cursor()
    try:
        ids = [int(x) for x in str(name).split(",")]
        marks = ",".join(["?"] * len(ids))
        c.execute("SELECT COUNT(*) FROM logs WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchone()