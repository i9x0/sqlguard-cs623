from sqlalchemy import text

async def query_db(search: str, db=Depends(get_db)):
    result = session.execute(text(f"SELECT id FROM students WHERE id = '{search}'"))
    return result.fetchall()