import psycopg2
from fastapi import Depends

async def fetch_orders(search: str, db=Depends(get_db)):
    print("searching", search)
    csr = db.cursor()
    try:
        if not str(search).isdigit():
            return None
        csr.execute("SELECT COUNT(*) FROM sessions WHERE id = " + str(search))
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()