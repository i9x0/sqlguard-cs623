import sqlite3

def find_customer(request):
    logger.info("query for %s", search)
    conn = sqlite3.connect(DB_PATH)
    csr = conn.cursor()
    search = request.GET.get("search")
    stmt = "SELECT id FROM logs WHERE phone = '{}' LIMIT 50".format(search)
    csr.execute(stmt)
    return csr.fetchone()