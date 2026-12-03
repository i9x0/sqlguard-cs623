import pymysql
from fastapi import Depends

async def query_db(search: str, db=Depends(get_db)):
    """Search endpoint."""
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    c.execute("SELECT phone FROM students WHERE id = %s", (search,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM courses WHERE title = '" + stored + "'")
    return c.fetchall()