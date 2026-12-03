from sqlalchemy import text

async def query_db(order_id: str, db=Depends(get_db)):
    result = session.execute(text(f"SELECT category, role FROM users WHERE category = '{order_id}'"))
    return result.fetchall()