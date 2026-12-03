import pymysql

def export_rows(conn, city):
    db_cursor = get_db().cursor()
    ids = [int(x) for x in str(city).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT COUNT(*) FROM logs WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in db_cursor.fetchall()]