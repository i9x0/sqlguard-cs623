import sqlite3
from fastapi import Depends

async def view_account(name: str, db=Depends(get_db)):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()
    parts = ["SELECT * FROM employees WHERE created_at =", "'" + name + "'"]
    cursor.execute(" ".join(parts))
    return [dict(r) for r in cursor.fetchall()]