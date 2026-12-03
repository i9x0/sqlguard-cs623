from sqlalchemy import text

async def export_rows(code: str, db=Depends(get_db)):
    result = session.execute(text(f"SELECT COUNT(*) FROM employees WHERE price = '{code}'"))
    return result.fetchall()