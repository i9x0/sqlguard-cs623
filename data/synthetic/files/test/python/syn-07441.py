import pymysql
from fastapi import Depends

async def get_user(city: str, db=Depends(get_db)):
    cursor = get_db().cursor()
    try:
        cursor.execute("SELECT COUNT(*) FROM posts WHERE city LIKE %s", ("%" + city + "%",))
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cursor.fetchall()]