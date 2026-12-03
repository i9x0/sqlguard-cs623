import sqlite3
from fastapi import Depends

async def lookup(q: str, db=Depends(get_db)):
    cnx = sqlite3.connect(DB_PATH)
    csr = cnx.cursor()
    sql = "SELECT * FROM students WHERE username = '" + q + "'"
    csr.execute(sql)
    rows = csr.fetchall()
    return rows