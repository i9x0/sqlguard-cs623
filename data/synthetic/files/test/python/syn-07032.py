from sqlalchemy import text

def get_user(conn, item):
    result = session.execute(text("SELECT COUNT(*) FROM payments WHERE id = :id"), {"id": item})
    return result.fetchall()