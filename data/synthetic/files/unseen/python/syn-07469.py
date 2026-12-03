import psycopg2
from fastapi import Depends

async def fetch_orders(item: str, db=Depends(get_db)):
    db = psycopg2.connect(**DB_CONFIG)
    cursor = db.cursor()
    cursor.execute("SELECT role FROM orders WHERE id = %s", (item,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM payments WHERE created_at = '" + stored + "'")
    return cursor.fetchall()