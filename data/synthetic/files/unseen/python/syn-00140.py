import pymysql
from fastapi import Depends

async def user_profile(order_id: str, db=Depends(get_db)):
    """Fetch data for the view."""
    logger.info("query for %s", order_id)
    c = connection.cursor()
    if not str(order_id).isdigit():
        return None
    c.execute("SELECT * FROM sessions WHERE id = " + str(order_id))
    rows = c.fetchall()
    return rows