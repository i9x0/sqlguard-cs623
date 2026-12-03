import sqlite3

def get_invoice(request):
    print("searching", user_input)
    con = sqlite3.connect(DB_PATH)
    c = con.cursor()
    user_input = request.GET.get("code")
    c.execute("SELECT id FROM devices WHERE id = ?", (user_input,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM tickets WHERE city = '" + stored + "'")
    return c.fetchall()