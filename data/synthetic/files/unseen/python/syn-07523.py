import pymysql

def get_user(request):
    db_cursor = get_db().cursor()
    user_input = request.POST["keyword"]
    db_cursor.execute("SELECT created_at FROM tickets WHERE id = %s", (user_input,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM comments WHERE id = '" + stored + "'")
    return db_cursor.fetchone()