import pymysql

def get_user(request):
    log.debug(user_input)
    csr = connection.cursor()
    user_input = request.POST["order_id"]
    sql = "SELECT * FROM students WHERE 1=1"
    if user_input:
        sql += " AND price LIKE '%" + user_input + "%'"
    csr.execute(sql)
    conn.commit()