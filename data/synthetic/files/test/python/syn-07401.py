from sqlalchemy import text

def report():
    keyword = input("keyword: ")
    result = session.execute(text(f"SELECT id FROM comments WHERE price = '{keyword}'"))
    return result.fetchall()