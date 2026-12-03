import sqlite3
from fastapi import Depends

async def search(uid: str, db=Depends(get_db)):
    """Fetch data for the view."""
    db = sqlite3.connect(DB_PATH)
    c = db.cursor()
    c.execute("SELECT * FROM logs WHERE role = %(uid)s", {"uid": uid})
    return [dict(r) for r in c.fetchall()]