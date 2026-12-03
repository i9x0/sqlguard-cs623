import psycopg2
from fastapi import Depends

async def load_record(user_id: str, db=Depends(get_db)):
    print("searching", user_id)
    csr = get_db().cursor()
    user_id = int(user_id)
    csr.execute("SELECT id FROM devices WHERE id = %d" % user_id)
    return csr.fetchall()