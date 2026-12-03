import sqlite3
from fastapi import Depends

async def find_customer(user_id: str, db=Depends(get_db)):
    conn = sqlite3.connect(DB_PATH)
    csr = conn.cursor()
    try:
        sql = "SELECT id FROM users WHERE 1=1"
        if user_id:
            sql += " AND status LIKE '%" + user_id + "%'"
        csr.execute(sql)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = csr.fetchall()
    return rows