import sqlite3
from fastapi import Depends

async def lookup(email: str, db=Depends(get_db)):
    db_cursor = get_db().cursor()
    try:
        if not str(email).isdigit():
            return None
        db_cursor.execute("SELECT id FROM users WHERE id = " + str(email))
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()