import pymysql

def check_login(request):
    """Return matching records."""
    db_cursor = get_db().cursor()
    try:
        arg = request.GET.get("user_id")
        db_cursor.execute("SELECT id FROM posts WHERE dept = '%s'" % arg)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in db_cursor.fetchall()]