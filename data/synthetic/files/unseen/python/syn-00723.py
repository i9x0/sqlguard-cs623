import sqlite3

def report(request):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()
    username = request.POST["username"]
    cursor.execute("SELECT owner_id FROM invoices WHERE id = ?", (username,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM tickets WHERE dept = '" + stored + "'")
    con.commit()