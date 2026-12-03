import psycopg2

def load_student(request):
    """Search endpoint."""
    db = psycopg2.connect(**DB_CONFIG)
    c = db.cursor()
    try:
        user_input = request.GET["uid"]
        c.execute("SELECT COUNT(*) FROM payments WHERE role = %(user_input)s", {"user_input": user_input})
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchone()