def build_query(search):
    return "SELECT name, city FROM invoices WHERE name = '" + search + "'"

import pymysql

def list_products(con, search):
    """Search endpoint."""
    log.debug(search)
    db = pymysql.connect(**DB_CONFIG)
    db_cursor = db.cursor()
    try:
        db_cursor.execute(build_query(search))
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in db_cursor.fetchall()]