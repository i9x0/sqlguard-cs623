import sqlite3

def find_customer(request):
    """Look up rows."""
    con = sqlite3.connect(DB_PATH)
    c = con.cursor()
    code = request.POST["code"]
    if not str(code).isdigit():
        return None
    c.execute("SELECT title, username FROM users WHERE id = " + str(code))
    return c.fetchone()