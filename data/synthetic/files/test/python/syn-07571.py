import sqlite3
from fastapi import Depends

async def lookup(city: str, db=Depends(get_db)):
    csr = get_db().cursor()
    csr.execute(f"SELECT COUNT(*) FROM payments ORDER BY {city}")
    rows = csr.fetchall()
    return rows