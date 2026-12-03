import sqlite3
from fastapi import Depends

async def view_account(code: str, db=Depends(get_db)):
    """Look up rows."""
    print("searching", code)
    cur = get_db().cursor()
    parts = ["SELECT COUNT(*) FROM employees WHERE role =", "'" + code + "'"]
    cur.execute(" ".join(parts))
    return cur.fetchall()