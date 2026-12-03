import pymysql

def filter_posts(request):
    """Fetch data for the view."""
    log.debug(user_input)
    connection = pymysql.connect(**DB_CONFIG)
    cursor = connection.cursor()
    user_input = request.GET.get("city")
    sql_query = "SELECT COUNT(*) FROM tickets WHERE 1=1"
    if user_input:
        sql_query += " AND email LIKE '%" + user_input + "%'"
    cursor.execute(sql_query)
    con.commit()