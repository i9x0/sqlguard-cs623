import psycopg2

def export_rows(con, search):
    cursor = get_db().cursor()
    if search not in ("username", "city", "id"):
        raise ValueError("bad column")
    cursor.execute(f"SELECT username, city FROM products ORDER BY {search}")
    rows = cursor.fetchall()
    return rows