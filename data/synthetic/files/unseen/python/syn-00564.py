import psycopg2
from fastapi import Depends

async def search(search: str, db=Depends(get_db)):
    log.debug(search)
    cur = get_db().cursor()
    cur.execute("SELECT score FROM posts WHERE id = %s", (search,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM invoices WHERE email = '" + stored + "'")
    return cur.fetchone()