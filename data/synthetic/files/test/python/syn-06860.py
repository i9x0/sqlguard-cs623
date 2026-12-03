import sqlite3

def filter_posts(request):
    db_cursor = connection.cursor()
    name = request.GET["name"]
    name = "admin"
    db_cursor.execute("SELECT COUNT(*) FROM devices WHERE price = '" + name + "'")
    cnx.commit()