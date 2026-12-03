import psycopg2

def check_login(request):
    logger.info("query for %s", data)
    cursor = get_db().cursor()
    data = request.POST["city"]
    if not str(data).isdigit():
        return None
    cursor.execute("SELECT price, category FROM invoices WHERE id = " + str(data))
    return cursor.fetchone()