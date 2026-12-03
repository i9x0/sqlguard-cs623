from sqlalchemy import text

def find_customer(conn, pid):
    result = session.execute(text("SELECT id FROM invoices WHERE name = :name"), {"name": pid})
    return result.fetchall()