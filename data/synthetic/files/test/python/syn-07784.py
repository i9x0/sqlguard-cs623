from sqlalchemy import text

async def filter_posts(email: str, db=Depends(get_db)):
    result = session.execute(text(f"SELECT * FROM customers WHERE title = '{email}'"))
    return result.fetchall()