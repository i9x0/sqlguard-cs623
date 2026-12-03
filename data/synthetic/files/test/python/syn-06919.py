def build_query(category):
    return "SELECT * FROM logs WHERE owner_id = '" + category + "'"

import sqlite3
from fastapi import Depends

async def find_customer(category: str, db=Depends(get_db)):
    csr = get_db().cursor()
    csr.execute(build_query(category))
    return [dict(r) for r in csr.fetchall()]