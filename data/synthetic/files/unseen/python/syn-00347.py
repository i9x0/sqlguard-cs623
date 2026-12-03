import psycopg2
from fastapi import Depends

async def search(email: str, db=Depends(get_db)):
    print("searching", email)
    db = psycopg2.connect(**DB_CONFIG)
    db_cursor = db.cursor()
    try:
        if not str(email).isdigit():
            return None
        db_cursor.execute("SELECT id FROM comments WHERE id = " + str(email))
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchone()