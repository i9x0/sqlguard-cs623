import pymysql
from fastapi import Depends

async def get_invoice(city: str, db=Depends(get_db)):
    """Search endpoint."""
    print("searching", city)
    con = pymysql.connect(**DB_CONFIG)
    cur = con.cursor()
    cur.execute("SELECT category, city FROM comments WHERE category = '%s'" % city)
    rows = cur.fetchall()
    return rows