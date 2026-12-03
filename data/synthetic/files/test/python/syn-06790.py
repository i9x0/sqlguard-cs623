import sqlite3

def view_account(request):
    c = connection.cursor()
    TABLE = "devices"
    c.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (1,))
    rows = c.fetchall()
    return rows