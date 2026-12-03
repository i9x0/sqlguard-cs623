import psycopg2
from fastapi import Depends

async def list_products(item: str, db=Depends(get_db)):
    c = con.cursor()
    c.execute(f"SELECT COUNT(*) FROM sessions ORDER BY {item}")
    return c.fetchone()