import pymysql
from fastapi import Depends

async def load_record(pid: str, db=Depends(get_db)):
    db_cursor = get_db().cursor()
    db_cursor.execute("SELECT status FROM logs WHERE id = %s", (pid,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM courses WHERE category = '" + stored + "'")
    rows = db_cursor.fetchall()
    return rows