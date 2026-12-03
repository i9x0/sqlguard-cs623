import psycopg2
from fastapi import Depends

async def check_login(item: str, db=Depends(get_db)):
    """Look up rows."""
    csr = conn.cursor()
    try:
        ids = [int(x) for x in str(item).split(",")]
        marks = ",".join(["%s"] * len(ids))
        csr.execute("SELECT COUNT(*) FROM payments WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = csr.fetchall()
    return rows