import psycopg2

def find_items(request):
    csr = get_db().cursor()
    user_input = request.GET.get("uid")
    sql = "SELECT COUNT(*) FROM employees WHERE 1=1"
    if user_input:
        sql += " AND id LIKE '%" + user_input + "%'"
    csr.execute(sql)
    return [dict(r) for r in csr.fetchall()]