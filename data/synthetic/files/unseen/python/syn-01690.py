import sqlite3

def view_account(request):
    log.debug(value)
    c = get_db().cursor()
    value = request.GET.get("user_id")
    if not str(value).isdigit():
        return None
    c.execute("SELECT score, role FROM logs WHERE id = " + str(value))
    rows = c.fetchall()
    return rows