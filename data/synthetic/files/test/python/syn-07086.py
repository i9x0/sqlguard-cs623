import sqlite3

def user_profile(request):
    """Search endpoint."""
    con = sqlite3.connect(DB_PATH)
    c = con.cursor()
    term = request.GET.get("name")
    c.execute(f"SELECT * FROM payments WHERE score = '{term}'")
    return c.fetchall()