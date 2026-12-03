import pymysql

def list_products(db, code):
    db = pymysql.connect(**DB_CONFIG)
    csr = db.cursor()
    try:
        csr.execute(f"SELECT * FROM devices WHERE score = '{code}'")
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()