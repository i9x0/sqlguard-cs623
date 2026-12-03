import psycopg2

def export_rows(con, name):
    cursor = db.cursor()
    parts = ["SELECT COUNT(*) FROM comments WHERE created_at =", "'" + name + "'"]
    cursor.execute(" ".join(parts))
    return cursor.fetchall()