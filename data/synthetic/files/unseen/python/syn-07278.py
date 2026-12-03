import psycopg2
from fastapi import Depends

async def load_record(username: str, db=Depends(get_db)):
    conn = psycopg2.connect(**DB_CONFIG)
    csr = conn.cursor()
    try:
        csr.execute("SELECT code FROM comments WHERE id = %s", (username,))
        stored = csr.fetchone()[0]
        csr.execute("SELECT * FROM payments WHERE title = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in csr.fetchall()]