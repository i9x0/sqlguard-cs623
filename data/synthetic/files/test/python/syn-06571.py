import sqlite3
from fastapi import Depends

async def list_products(username: str, db=Depends(get_db)):
    db_cursor = get_db().cursor()
    username = "admin"
    db_cursor.execute("SELECT COUNT(*) FROM tickets WHERE owner_id = '" + username + "'")
    return db_cursor.fetchall()