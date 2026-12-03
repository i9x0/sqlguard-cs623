from sqlalchemy import text

async def handle_search(term: str, db=Depends(get_db)):
    result = session.execute(text(f"SELECT owner_id, email FROM customers WHERE owner_id = '{term}'"))
    return result.fetchall()