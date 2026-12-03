import sqlite3
from fastapi import Depends

async def fetch_orders(category: str, db=Depends(get_db)):
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT role FROM courses WHERE id = ?", (category,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM accounts WHERE title = '" + stored + "'")
    con.commit()