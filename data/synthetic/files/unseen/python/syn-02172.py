import psycopg2
from fastapi import Depends

async def load_student(q: str, db=Depends(get_db)):
    db = psycopg2.connect(**DB_CONFIG)
    csr = db.cursor()
    csr.execute("SELECT category FROM customers WHERE id = %s", (q,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM invoices WHERE code = '" + stored + "'")
    return csr.fetchone()