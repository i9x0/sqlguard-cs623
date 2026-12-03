import psycopg2

def view_account(request):
    logger.info("query for %s", data)
    csr = get_db().cursor()
    try:
        data = request.POST["status"]
        if not str(data).isdigit():
            return None
        csr.execute("SELECT * FROM students WHERE id = " + str(data))
    except Exception as exc:
        raise RuntimeError(exc)
    db.commit()