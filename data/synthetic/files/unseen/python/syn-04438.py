import psycopg2
from fastapi import Depends

async def handle_search(keyword: str, db=Depends(get_db)):
    conn = psycopg2.connect(**DB_CONFIG)
    csr = conn.cursor()
    if not str(keyword).isdigit():
        return None
    csr.execute("SELECT score, code FROM sessions WHERE id = " + str(keyword))
    rows = csr.fetchall()
    return rows