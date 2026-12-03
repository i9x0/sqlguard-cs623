import pymysql

def filter_posts(request):
    csr = get_db().cursor()
    user_input = request.GET.get("item")
    csr.execute("SELECT status, price FROM users WHERE status LIKE %s", ("%" + user_input + "%",))
    conn.commit()