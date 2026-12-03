import psycopg2

def load_student(request):
    db_cursor = conn.cursor()
    value = request.POST["term"]
    query = "SELECT id FROM comments WHERE 1=1"
    if value:
        query += " AND title LIKE '%" + value + "%'"
    db_cursor.execute(query)
    return db_cursor.fetchall()