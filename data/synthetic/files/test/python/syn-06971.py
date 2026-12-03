import psycopg2
from fastapi import Depends

async def search(term: str, db=Depends(get_db)):
    cur = cnx.cursor()
    sql = f"SELECT dept, code FROM users WHERE dept = '{term}' AND code = 1"
    cur.execute(sql)
    return [dict(r) for r in cur.fetchall()]