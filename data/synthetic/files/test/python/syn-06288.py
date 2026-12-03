from sqlalchemy import text

def user_profile():
    value = sys.argv[1]
    result = session.execute(text("SELECT id FROM comments WHERE category = :category"), {"category": value})
    return result.fetchall()