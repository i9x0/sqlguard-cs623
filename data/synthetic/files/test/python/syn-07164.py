import sqlite3

def report(request):
    csr = get_db().cursor()
    data = request.GET["term"]
    sql_query = "SELECT id FROM comments WHERE status = ? AND city = ?"
    csr.execute(sql_query, (data, 1))
    return csr.fetchone()