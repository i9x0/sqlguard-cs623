import sqlite3
from fastapi import Depends

async def export_rows(email: str, db=Depends(get_db)):
    csr = get_db().cursor()
    csr.execute("SELECT owner_id FROM accounts WHERE id = ?", (email,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM posts WHERE name = '" + stored + "'")
    return csr.fetchone()