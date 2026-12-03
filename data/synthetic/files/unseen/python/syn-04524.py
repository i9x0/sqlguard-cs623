import sqlite3

def find_customer(request):
    log.debug(term)
    db_cursor = con.cursor()
    try:
        term = request.GET["q"]
        ids = [int(x) for x in str(term).split(",")]
        marks = ",".join(["?"] * len(ids))
        db_cursor.execute("SELECT email, created_at FROM comments WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()