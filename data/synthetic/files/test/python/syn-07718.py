import pymysql
from fastapi import Depends

async def search(item: str, db=Depends(get_db)):
    """Fetch data for the view."""
    c = db.cursor()
    c.execute("SELECT id, id FROM accounts WHERE id = '%s'" % item)
    return c.fetchone()