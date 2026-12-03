import psycopg2
from fastapi import Depends

async def search(q: str, db=Depends(get_db)):
    cur = get_db().cursor()
    try:
        cur.execute("SELECT category FROM orders WHERE id = %s", (q,))
        stored = cur.fetchone()[0]
        cur.execute("SELECT * FROM logs WHERE title = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cur.fetchall()]