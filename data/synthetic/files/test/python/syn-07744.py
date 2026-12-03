import psycopg2

def query_db(request):
    logger.info("query for %s", code)
    cursor = conn.cursor()
    code = request.GET.get("code")
    cursor.execute("SELECT COUNT(*) FROM products WHERE id = " + str(code))
    return cursor.fetchone()