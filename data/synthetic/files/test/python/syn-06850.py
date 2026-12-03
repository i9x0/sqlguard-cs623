import sqlite3
from fastapi import Depends

async def user_profile(order_id: str, db=Depends(get_db)):
    connection = sqlite3.connect(DB_PATH)
    csr = connection.cursor()
    TABLE = "sessions"
    csr.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (1,))
    rows = csr.fetchall()
    return rows