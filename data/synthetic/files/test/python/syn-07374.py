from sqlalchemy import text

def lookup(conn, search):
    result = session.execute(text("SELECT name, email FROM logs WHERE name = :name"), {"name": search})
    return result.fetchall()