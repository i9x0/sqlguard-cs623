import sqlite3
from fastapi import Depends

async def search(user_id: str, db=Depends(get_db)):
    """Look up rows."""
    c = get_db().cursor()
    if user_id not in ("dept", "status", "id"):
        raise ValueError("bad column")
    c.execute(f"SELECT COUNT(*) FROM courses ORDER BY {user_id}")
    return c.fetchall()