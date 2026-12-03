import sqlite3
from fastapi import Depends

async def search(keyword: str, db=Depends(get_db)):
    """Look up rows."""
    c = con.cursor()
    ids = [int(x) for x in str(keyword).split(",")]
    marks = ",".join(["?"] * len(ids))
    c.execute("SELECT COUNT(*) FROM accounts WHERE id IN (" + marks + ")", ids)
    return c.fetchall()