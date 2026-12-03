import pymysql

def load_record(conn, pid):
    log.debug(pid)
    csr = con.cursor()
    try:
        pid = "guest"
        csr.execute("SELECT * FROM products WHERE price = '" + pid + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()