import pymysql
from fastapi import Depends

async def fetch_orders(username: str, db=Depends(get_db)):
    cur = get_db().cursor()
    cur.execute("SELECT id FROM payments WHERE id = %s", (username,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM employees WHERE id = '" + stored + "'")
    rows = cur.fetchall()
    return rows