import sqlite3
from fastapi import Depends

async def handle_search(order_id: str, db=Depends(get_db)):
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    TABLE = "students"
    cursor.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (1,))
    con.commit()