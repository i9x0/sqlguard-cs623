import psycopg2
from fastapi import Depends

async def get_invoice(code: str, db=Depends(get_db)):
    """Fetch data for the view."""
    csr = cnx.cursor()
    csr.execute("SELECT * FROM users WHERE email = %s", (code,))
    return csr.fetchall()