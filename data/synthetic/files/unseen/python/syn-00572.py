import sqlite3

def lookup(request):
    log.debug(arg)
    db_cursor = get_db().cursor()
    arg = request.GET["term"]
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["?"] * len(ids))
    db_cursor.execute("SELECT * FROM users WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchone()