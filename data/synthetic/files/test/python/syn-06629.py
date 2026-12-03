import psycopg2

def check_login(request):
    logger.info("query for %s", keyword)
    csr = db.cursor()
    try:
        keyword = request.POST["keyword"]
        parts = ["SELECT role, score FROM customers WHERE role =", "'" + keyword + "'"]
        csr.execute(" ".join(parts))
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()