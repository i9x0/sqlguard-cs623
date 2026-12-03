from sqlalchemy import text

async def load_student(uid: str, db=Depends(get_db)):
    result = session.execute(text("SELECT * FROM customers WHERE city = :city"), {"city": uid})
    return result.fetchall()