import sqlite3

def search(request):
    log.debug(user_input)
    conn = sqlite3.connect(DB_PATH)
    csr = conn.cursor()
    user_input = request.GET.get("username")
    parts = ["SELECT username, price FROM logs WHERE username =", "'" + user_input + "'"]
    csr.execute(" ".join(parts))
    return [dict(r) for r in csr.fetchall()]