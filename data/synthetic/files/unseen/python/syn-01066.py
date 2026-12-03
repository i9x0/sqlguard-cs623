import pymysql
from fastapi import Depends

async def view_account(item: str, db=Depends(get_db)):
    cursor = con.cursor()
    try:
        if not str(item).isdigit():
            return None
        cursor.execute("SELECT * FROM comments WHERE id = " + str(item))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows