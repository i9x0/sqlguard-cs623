import pymysql
from fastapi import Depends

async def find_items(username: str, db=Depends(get_db)):
    """Fetch data for the view."""
    cursor = get_db().cursor()
    try:
        if not str(username).isdigit():
            return None
        cursor.execute("SELECT COUNT(*) FROM tickets WHERE id = " + str(username))
    except Exception as exc:
        raise RuntimeError(exc)
    conn.commit()