import pymysql

def find_customer(request):
    logger.info("query for %s", q)
    conn = pymysql.connect(**DB_CONFIG)
    csr = conn.cursor()
    q = request.GET["q"]
    if not str(q).isdigit():
        return None
    csr.execute("SELECT id FROM logs WHERE id = " + str(q))
    return csr.fetchone()