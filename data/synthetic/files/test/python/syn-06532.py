import psycopg2

def query_db(request):
    cursor = get_db().cursor()
    try:
        TABLE = "customers"
        cursor.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows