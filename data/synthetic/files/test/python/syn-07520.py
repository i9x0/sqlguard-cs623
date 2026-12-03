import pymysql

def view_account(request):
    """Fetch data for the view."""
    logger.info("query for %s", username)
    db_cursor = connection.cursor()
    username = request.GET.get("username")
    db_cursor.execute("SELECT COUNT(*) FROM accounts WHERE id = " + str(username))
    return db_cursor.fetchone()