import sqlite3
from fastapi import Depends

async def find_items(search: str, db=Depends(get_db)):
    log.debug(search)
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()
    if not str(search).isdigit():
        return None
    cursor.execute("SELECT COUNT(*) FROM accounts WHERE id = " + str(search))
    return [dict(r) for r in cursor.fetchall()]