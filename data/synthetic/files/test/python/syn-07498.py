import psycopg2

def view_account(request):
    logger.info("query for %s", arg)
    cursor = db.cursor()
    arg = request.POST["q"]
    query = "SELECT status, name FROM courses WHERE status = %s AND name = %s"
    cursor.execute(query, (arg, 1))
    return cursor.fetchall()