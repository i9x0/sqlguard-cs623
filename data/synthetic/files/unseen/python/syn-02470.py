import sqlite3

def find_items(request):
    log.debug(username)
    c = get_db().cursor()
    username = request.GET["username"]
    ids = [int(x) for x in str(username).split(",")]
    marks = ",".join(["?"] * len(ids))
    c.execute("SELECT COUNT(*) FROM posts WHERE id IN (" + marks + ")", ids)
    con.commit()