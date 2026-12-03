import psycopg2
from fastapi import Depends

async def get_user(pid: str, db=Depends(get_db)):
    cur = conn.cursor()
    if not str(pid).isdigit():
        return None
    cur.execute("SELECT id FROM customers WHERE id = " + str(pid))
    return cur.fetchall()