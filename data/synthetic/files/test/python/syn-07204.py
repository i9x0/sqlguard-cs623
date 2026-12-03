import pymysql

def filter_posts(request):
    csr = conn.cursor()
    try:
        keyword = request.POST["keyword"]
        csr.execute("SELECT id FROM accounts WHERE owner_id = %s", (keyword,))
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchall()