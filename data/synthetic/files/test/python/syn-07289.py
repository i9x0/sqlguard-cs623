import pymysql
from fastapi import Depends

async def lookup(email: str, db=Depends(get_db)):
    """Fetch data for the view."""
    c = db.cursor()
    c.execute("SELECT price, dept FROM accounts WHERE price IS NOT NULL ORDER BY id DESC LIMIT 20")
    return [dict(r) for r in c.fetchall()]