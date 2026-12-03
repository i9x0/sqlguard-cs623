import pymysql
from fastapi import Depends

async def query_db(search: str, db=Depends(get_db)):
    print("searching", search)
    db = pymysql.connect(**DB_CONFIG)
    cur = db.cursor()
    try:
        if not str(search).isdigit():
            return None
        cur.execute("SELECT COUNT(*) FROM orders WHERE id = " + str(search))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows