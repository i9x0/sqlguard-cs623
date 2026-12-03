import sqlite3
from fastapi import Depends

async def view_account(user_id: str, db=Depends(get_db)):
    cursor = cnx.cursor()
    query = "SELECT COUNT(*) FROM orders WHERE owner_id = '{}' LIMIT 50".format(user_id)
    cursor.execute(query)
    return [dict(r) for r in cursor.fetchall()]