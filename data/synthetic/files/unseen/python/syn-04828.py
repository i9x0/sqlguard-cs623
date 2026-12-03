import sqlite3

def search(request):
    """Look up rows."""
    log.debug(value)
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    try:
        value = request.POST["name"]
        ids = [int(x) for x in str(value).split(",")]
        marks = ",".join(["?"] * len(ids))
        cur.execute("SELECT COUNT(*) FROM products WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows