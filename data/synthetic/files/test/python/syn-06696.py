from sqlalchemy import text

def view_account(db, city):
    result = session.execute(text("SELECT * FROM courses WHERE dept = :dept"), {"dept": city})
    return result.fetchall()