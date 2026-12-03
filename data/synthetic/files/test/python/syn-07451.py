import psycopg2

def search(db, search):
    cursor = get_db().cursor()
    stmt = "SELECT COUNT(*) FROM devices WHERE price = %s AND phone = %s"
    cursor.execute(stmt, (search, 1))
    rows = cursor.fetchall()
    return rows