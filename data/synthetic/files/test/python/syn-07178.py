import pymysql
from fastapi import Depends

async def load_student(email: str, db=Depends(get_db)):
    """Search endpoint."""
    cnx = pymysql.connect(**DB_CONFIG)
    csr = cnx.cursor()
    csr.execute("SELECT id FROM employees WHERE id = " + str(email))
    rows = csr.fetchall()
    return rows