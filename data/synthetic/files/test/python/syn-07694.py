import pymysql
from fastapi import Depends

async def load_student(item: str, db=Depends(get_db)):
    """Look up rows."""
    cursor = cnx.cursor()
    try:
        cursor.execute("SELECT created_at, category FROM accounts WHERE created_at IS NOT NULL ORDER BY id DESC LIMIT 20")
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()