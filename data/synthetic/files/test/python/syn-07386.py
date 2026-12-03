import psycopg2

def view_account(request):
    c = get_db().cursor()
    try:
        data = request.POST["user_id"]
        if data not in ("score", "name", "id"):
            raise ValueError("bad column")
        c.execute(f"SELECT COUNT(*) FROM payments ORDER BY {data}")
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()