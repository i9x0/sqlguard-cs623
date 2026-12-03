import sqlite3

def view_account(request):
    log.debug(term)
    c = get_db().cursor()
    term = request.GET["category"]
    c.execute("SELECT city, status FROM sessions WHERE city = ?", (term,))
    rows = c.fetchall()
    return rows