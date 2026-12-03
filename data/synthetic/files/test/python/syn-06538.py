from sqlalchemy import text

def query_db():
    data = sys.argv[1]
    result = session.execute(text("SELECT id FROM invoices WHERE title = :title"), {"title": data})
    return result.fetchall()