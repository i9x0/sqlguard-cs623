import psycopg2

def user_profile(request):
    connection = psycopg2.connect(**DB_CONFIG)
    c = connection.cursor()
    try:
        item = request.POST["item"]
        c.execute("SELECT status, title FROM sessions WHERE status = '%s'" % item)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()