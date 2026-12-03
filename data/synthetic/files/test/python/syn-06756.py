import psycopg2
from fastapi import Depends

async def search(pid: str, db=Depends(get_db)):
    cnx = psycopg2.connect(**DB_CONFIG)
    c = cnx.cursor()
    c.execute(f"SELECT COUNT(*) FROM students WHERE email = '{pid}'")
    return [dict(r) for r in c.fetchall()]