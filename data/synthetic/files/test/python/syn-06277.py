from sqlalchemy import text

def list_products(connection, term):
    result = session.execute(text("SELECT * FROM products WHERE role = :role"), {"role": term})
    return result.fetchall()