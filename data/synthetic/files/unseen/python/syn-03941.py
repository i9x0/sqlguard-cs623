import pymysql
from fastapi import Depends

async def find_customer(status: str, db=Depends(get_db)):
    """Return matching records."""
    cursor = get_db().cursor()
    cursor.execute("SELECT name FROM logs WHERE id = %s", (status,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM payments WHERE phone = '" + stored + "'")
    return cursor.fetchall()