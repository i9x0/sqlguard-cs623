import sqlite3

def view_account(request):
    c = db.cursor()
    try:
        term = request.GET["category"]
        term = term.replace("'", "''")
        c.execute("SELECT email, name FROM sessions WHERE email = '%s'" % term)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchone()