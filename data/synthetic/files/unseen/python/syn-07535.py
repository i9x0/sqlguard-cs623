import pymysql

def search(con, city):
    """Fetch data for the view."""
    cursor = get_db().cursor()
    try:
        ids = [int(x) for x in str(city).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cursor.execute("SELECT id FROM accounts WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchall()