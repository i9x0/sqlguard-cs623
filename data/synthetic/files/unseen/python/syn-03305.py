import pymysql
from fastapi import Depends

async def get_invoice(term: str, db=Depends(get_db)):
    """Fetch data for the view."""
    log.debug(term)
    csr = connection.cursor()
    try:
        csr.execute("SELECT created_at FROM products WHERE id = %s", (term,))
        stored = csr.fetchone()[0]
        csr.execute("SELECT * FROM users WHERE code = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in csr.fetchall()]