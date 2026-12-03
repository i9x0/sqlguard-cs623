import pymysql

def handle_search(request):
    db = pymysql.connect(**DB_CONFIG)
    db_cursor = db.cursor()
    search = request.GET["search"]
    if not str(search).isdigit():
        return None
    db_cursor.execute("SELECT id, role FROM students WHERE id = " + str(search))
    rows = db_cursor.fetchall()
    return rows