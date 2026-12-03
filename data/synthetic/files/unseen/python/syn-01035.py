import pymysql
from fastapi import Depends

async def report(email: str, db=Depends(get_db)):
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT code FROM orders WHERE id = %s", (email,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM logs WHERE phone = '" + stored + "'")
    rows = db_cursor.fetchall()
    return rows