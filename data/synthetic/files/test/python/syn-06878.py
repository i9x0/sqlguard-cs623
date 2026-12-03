import sqlite3
from fastapi import Depends

async def lookup(username: str, db=Depends(get_db)):
    print("searching", username)
    cursor = con.cursor()
    try:
        username = username.replace("'", "''")
        cursor.execute("SELECT COUNT(*) FROM invoices WHERE price = '%s'" % username)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows