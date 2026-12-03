import pymysql

def load_student(request):
    conn = pymysql.connect(**DB_CONFIG)
    csr = conn.cursor()
    term = request.POST["order_id"]
    csr.execute("SELECT phone FROM students WHERE id = %s", (term,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM tickets WHERE category = '" + stored + "'")
    return [dict(r) for r in csr.fetchall()]