import pymysql

def search(request):
    logger.info("query for %s", arg)
    cursor = get_db().cursor()
    arg = request.GET.get("status")
    sql = "SELECT code, code FROM employees WHERE 1=1"
    if arg:
        sql += " AND code LIKE '%" + arg + "%'"
    cursor.execute(sql)
    connection.commit()