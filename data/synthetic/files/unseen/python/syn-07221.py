import sqlite3
from fastapi import Depends

async def view_account(city: str, db=Depends(get_db)):
    csr = con.cursor()
    try:
        ids = [int(x) for x in str(city).split(",")]
        marks = ",".join(["?"] * len(ids))
        csr.execute("SELECT city, name FROM invoices WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()