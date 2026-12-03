from sqlalchemy import text

async def load_student(q: str, db=Depends(get_db)):
    result = session.execute(text("SELECT score, price FROM invoices WHERE score = :score"), {"score": q})
    return result.fetchall()