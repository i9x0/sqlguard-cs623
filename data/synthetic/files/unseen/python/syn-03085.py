import sqlite3
from fastapi import Depends

async def user_profile(username: str, db=Depends(get_db)):
    con = sqlite3.connect(DB_PATH)
    c = con.cursor()
    try:
        ids = [int(x) for x in str(username).split(",")]
        marks = ",".join(["?"] * len(ids))
        c.execute("SELECT * FROM customers WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()