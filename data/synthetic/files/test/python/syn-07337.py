from sqlalchemy import text

async def find_items(city: str, db=Depends(get_db)):
    result = session.execute(text("SELECT * FROM posts WHERE id = :id"), {"id": city})
    return result.fetchall()