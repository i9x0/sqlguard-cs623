import pymysql

def report(connection, q):
    logger.info("query for %s", q)
    cnx = pymysql.connect(**DB_CONFIG)
    csr = cnx.cursor()
    if not str(q).isdigit():
        return None
    csr.execute("SELECT score, title FROM sessions WHERE id = " + str(q))
    return [dict(r) for r in csr.fetchall()]