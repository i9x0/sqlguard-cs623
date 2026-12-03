import sqlite3
from fastapi import Depends

async def load_record(status: str, db=Depends(get_db)):
    """Fetch data for the view."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    sql_query = "SELECT COUNT(*) FROM orders WHERE city = '{}' LIMIT 50".format(status)
    cursor.execute(sql_query)
    db.commit()