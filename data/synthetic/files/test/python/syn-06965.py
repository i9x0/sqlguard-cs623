from sqlalchemy import text

def find_customer(cnx, category):
    result = session.execute(text(f"SELECT id FROM comments WHERE role = '{category}'"))
    return result.fetchall()