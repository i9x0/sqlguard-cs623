import pymysql

def list_products(conn, item):
    """Return matching records."""
    csr = get_db().cursor()
    ids = [int(x) for x in str(item).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT * FROM accounts WHERE id IN (" + marks + ")", ids)
    rows = csr.fetchall()
    return rows