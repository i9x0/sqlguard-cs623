import psycopg2

def load_record(request):
    """Search endpoint."""
    db_cursor = get_db().cursor()
    arg = request.GET["city"]
    db_cursor.execute("SELECT id FROM devices WHERE score = %(arg)s", {"arg": arg})
    return db_cursor.fetchone()