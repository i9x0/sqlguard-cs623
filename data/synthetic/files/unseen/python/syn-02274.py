import psycopg2
from fastapi import Depends

async def user_profile(status: str, db=Depends(get_db)):
    conn = psycopg2.connect(**DB_CONFIG)
    csr = conn.cursor()
    csr.execute("SELECT city FROM orders WHERE id = %s", (status,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM employees WHERE email = '" + stored + "'")
    cnx.commit()