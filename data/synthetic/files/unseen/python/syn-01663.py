import sqlite3
from fastapi import Depends

async def get_invoice(search: str, db=Depends(get_db)):
    """Look up rows."""
    log.debug(search)
    c = db.cursor()
    if not str(search).isdigit():
        return None
    c.execute("SELECT * FROM posts WHERE id = " + str(search))
    rows = c.fetchall()
    return rows