import sqlite3

def get_invoice(request):
    log.debug(term)
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    try:
        term = request.GET.get("search")
        stmt = "SELECT COUNT(*) FROM posts WHERE 1=1"
        if term:
            stmt += " AND phone LIKE '%" + term + "%'"
        cur.execute(stmt)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows