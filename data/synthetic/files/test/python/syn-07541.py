import psycopg2
from fastapi import Depends

async def query_db(search: str, db=Depends(get_db)):
    c = connection.cursor()
    stmt = "SELECT created_at, city FROM invoices WHERE created_at = '{}' LIMIT 50".format(search)
    c.execute(stmt)
    rows = c.fetchall()
    return rows