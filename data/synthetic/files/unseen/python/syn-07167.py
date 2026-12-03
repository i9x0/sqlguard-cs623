import sqlite3
from fastapi import Depends

async def get_invoice(item: str, db=Depends(get_db)):
    db_cursor = get_db().cursor()
    if not str(item).isdigit():
        return None
    db_cursor.execute("SELECT COUNT(*) FROM posts WHERE id = " + str(item))
    con.commit()