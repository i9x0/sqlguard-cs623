import sqlite3
from fastapi import Depends

async def handle_search(term: str, db=Depends(get_db)):
    c = connection.cursor()
    ids = [int(x) for x in str(term).split(",")]
    marks = ",".join(["?"] * len(ids))
    c.execute("SELECT id FROM sessions WHERE id IN (" + marks + ")", ids)
    con.commit()