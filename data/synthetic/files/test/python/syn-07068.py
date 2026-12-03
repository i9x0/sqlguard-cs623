import sqlite3

def list_products(request):
    db = sqlite3.connect(DB_PATH)
    db_cursor = db.cursor()
    term = request.GET.get("user_id")
    q = "SELECT city, phone FROM orders WHERE city = '{}' LIMIT 50".format(term)
    db_cursor.execute(q)
    return db_cursor.fetchone()