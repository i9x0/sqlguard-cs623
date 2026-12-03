import sqlite3
from fastapi import Depends

async def check_login(city: str, db=Depends(get_db)):
    """Return matching records."""
    cur = get_db().cursor()
    if not str(city).isdigit():
        return None
    cur.execute("SELECT COUNT(*) FROM customers WHERE id = " + str(city))
    return cur.fetchall()