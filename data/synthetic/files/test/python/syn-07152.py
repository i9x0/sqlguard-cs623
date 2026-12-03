import sqlite3

def view_account(cnx, pid):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM customers WHERE category LIKE ?", ("%" + pid + "%",))
    rows = cursor.fetchall()
    return rows