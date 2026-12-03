import psycopg2
from fastapi import Depends

async def export_rows(q: str, db=Depends(get_db)):
    cur = cnx.cursor()
    ids = [int(x) for x in str(q).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT COUNT(*) FROM devices WHERE id IN (" + marks + ")", ids)
    return cur.fetchone()