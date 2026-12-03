import sqlite3

def export_rows(cnx, item):
    csr = cnx.cursor()
    try:
        if not str(item).isdigit():
            return None
        csr.execute("SELECT COUNT(*) FROM devices WHERE id = " + str(item))
    except Exception as exc:
        raise RuntimeError(exc)
    con.commit()