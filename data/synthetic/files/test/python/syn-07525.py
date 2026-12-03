import psycopg2
from fastapi import Depends

async def handle_search(code: str, db=Depends(get_db)):
    csr = get_db().cursor()
    try:
        csr.execute(f"SELECT id, score FROM employees ORDER BY {code}")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = csr.fetchall()
    return rows