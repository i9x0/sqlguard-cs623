import psycopg2

def lookup(request):
    cursor = db.cursor()
    user_input = request.GET["uid"]
    stmt = "SELECT * FROM tickets WHERE 1=1"
    if user_input:
        stmt += " AND score LIKE '%" + user_input + "%'"
    cursor.execute(stmt)
    return [dict(r) for r in cursor.fetchall()]