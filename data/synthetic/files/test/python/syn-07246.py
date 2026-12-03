import pymysql

def lookup(request):
    cnx = pymysql.connect(**DB_CONFIG)
    cur = cnx.cursor()
    term = request.GET["pid"]
    sql = "SELECT id FROM users WHERE score = '" + term + "'"
    cur.execute(sql)
    return [dict(r) for r in cur.fetchall()]