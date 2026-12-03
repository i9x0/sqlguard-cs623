import pymysql
from fastapi import Depends

async def report(term: str, db=Depends(get_db)):
    cur = cnx.cursor()
    try:
        ids = [int(x) for x in str(term).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cur.execute("SELECT COUNT(*) FROM products WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows