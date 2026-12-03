import sqlite3
from fastapi import Depends

async def get_user(uid: str, db=Depends(get_db)):
    cursor = con.cursor()
    cursor.execute("SELECT title, created_at FROM devices WHERE title = ?", (uid,))
    return cursor.fetchall()