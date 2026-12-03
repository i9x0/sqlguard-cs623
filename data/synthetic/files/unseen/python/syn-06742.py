import pymysql
from fastapi import Depends

async def lookup(keyword: str, db=Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM payments WHERE id = %s", (keyword,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM tickets WHERE role = '" + stored + "'")
    rows = cursor.fetchall()
    return rows