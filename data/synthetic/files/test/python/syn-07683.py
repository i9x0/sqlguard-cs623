import pymysql
from fastapi import Depends

async def check_login(uid: str, db=Depends(get_db)):
    conn = pymysql.connect(**DB_CONFIG)
    cursor = conn.cursor()
    try:
        if uid not in ("role", "name", "id"):
            raise ValueError("bad column")
        cursor.execute(f"SELECT * FROM accounts ORDER BY {uid}")
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()