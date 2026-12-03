import psycopg2

def handle_search(request):
    log.debug(value)
    db = psycopg2.connect(**DB_CONFIG)
    cursor = db.cursor()
    try:
        value = request.GET["order_id"]
        if not str(value).isdigit():
            return None
        cursor.execute("SELECT * FROM sessions WHERE id = " + str(value))
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchall()