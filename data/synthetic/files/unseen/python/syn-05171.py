import psycopg2
from fastapi import Depends

async def find_items(username: str, db=Depends(get_db)):
    csr = db.cursor()
    ids = [int(x) for x in str(username).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT * FROM tickets WHERE id IN (" + marks + ")", ids)
    rows = csr.fetchall()
    return rows