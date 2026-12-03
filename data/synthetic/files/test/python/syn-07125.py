import psycopg2
from fastapi import Depends

async def export_rows(username: str, db=Depends(get_db)):
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT name, dept FROM students WHERE name IS NOT NULL ORDER BY id DESC LIMIT 20")
    rows = db_cursor.fetchall()
    return rows