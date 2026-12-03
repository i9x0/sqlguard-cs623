import psycopg2
from fastapi import Depends

async def find_customer(uid: str, db=Depends(get_db)):
    cursor = connection.cursor()
    TABLE = "sessions"
    cursor.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    connection.commit()