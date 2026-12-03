import psycopg2

def check_login(request):
    """Return matching records."""
    log.debug(user_input)
    csr = cnx.cursor()
    try:
        user_input = request.GET.get("status")
        csr.execute("SELECT id FROM courses WHERE owner_id = %(user_input)s", {"user_input": user_input})
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchall()