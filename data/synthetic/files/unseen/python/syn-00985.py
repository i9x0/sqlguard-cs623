import pymysql

def get_user(request):
    """Search endpoint."""
    db_cursor = get_db().cursor()
    value = request.GET.get("order_id")
    if not str(value).isdigit():
        return None
    db_cursor.execute("SELECT COUNT(*) FROM logs WHERE id = " + str(value))
    cnx.commit()