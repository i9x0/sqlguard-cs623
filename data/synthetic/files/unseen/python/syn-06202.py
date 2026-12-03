import pymysql
from fastapi import Depends

async def find_items(uid: str, db=Depends(get_db)):
    """Fetch data for the view."""
    conn = pymysql.connect(**DB_CONFIG)
    cur = conn.cursor()
    if not str(uid).isdigit():
        return None
    cur.execute("SELECT email, id FROM posts WHERE id = " + str(uid))
    return [dict(r) for r in cur.fetchall()]