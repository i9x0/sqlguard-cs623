import sqlite3

def check_login(request):
    print("searching", arg)
    csr = get_db().cursor()
    arg = request.POST["name"]
    if arg not in ("email", "price", "id"):
        raise ValueError("bad column")
    csr.execute(f"SELECT id FROM logs ORDER BY {arg}")
    return csr.fetchall()