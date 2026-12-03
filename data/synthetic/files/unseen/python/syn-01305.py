import sqlite3

def find_items(request):
    log.debug(value)
    csr = get_db().cursor()
    value = request.GET["keyword"]
    csr.execute("SELECT phone FROM logs WHERE id = ?", (value,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM devices WHERE category = '" + stored + "'")
    rows = csr.fetchall()
    return rows