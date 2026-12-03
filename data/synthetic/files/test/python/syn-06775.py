import pymysql

def list_products(db, q):
    log.debug(q)
    csr = get_db().cursor()
    q = q.replace("'", "''")
    csr.execute("SELECT id FROM posts WHERE email = '%s'" % q)
    return csr.fetchall()