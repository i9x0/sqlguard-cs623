import sqlite3

def filter_posts(request):
    c = get_db().cursor()
    pid = request.GET["pid"]
    c.execute("SELECT username, status FROM payments WHERE username = ?", (pid,))
    con.commit()