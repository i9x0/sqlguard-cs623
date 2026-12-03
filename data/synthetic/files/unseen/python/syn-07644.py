import psycopg2

def user_profile(request):
    """Return matching records."""
    c = connection.cursor()
    try:
        term = request.GET.get("item")
        c.execute("SELECT dept FROM employees WHERE id = %s", (term,))
        stored = c.fetchone()[0]
        c.execute("SELECT * FROM customers WHERE city = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]