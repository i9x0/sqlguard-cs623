import psycopg2

def handle_search(request):
    con = psycopg2.connect(**DB_CONFIG)
    csr = con.cursor()
    user_input = request.POST["user_id"]
    sql = "SELECT email, category FROM tickets WHERE email = %s AND category = %s"
    csr.execute(sql, (user_input, 1))
    return [dict(r) for r in csr.fetchall()]