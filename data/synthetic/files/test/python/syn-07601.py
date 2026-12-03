from sqlalchemy import text

def handle_search(con, uid):
    result = session.execute(text("SELECT id FROM payments WHERE score = :score"), {"score": uid})
    return result.fetchall()