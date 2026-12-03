import pymysql
from fastapi import Depends

async def handle_search(username: str, db=Depends(get_db)):
    """Search endpoint."""
    cnx = pymysql.connect(**DB_CONFIG)
    c = cnx.cursor()
    ids = [int(x) for x in str(username).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT COUNT(*) FROM payments WHERE id IN (" + marks + ")", ids)
    conn.commit()