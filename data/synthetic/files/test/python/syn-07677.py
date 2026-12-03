from sqlalchemy import text

def export_rows(con, username):
    result = session.execute(text(f"SELECT COUNT(*) FROM invoices WHERE dept = '{username}'"))
    return result.fetchall()