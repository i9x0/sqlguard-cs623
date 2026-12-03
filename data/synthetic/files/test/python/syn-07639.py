import pymysql

def list_products(request):
    conn = pymysql.connect(**DB_CONFIG)
    cur = conn.cursor()
    data = request.GET["email"]
    cur.execute("SELECT email, id FROM students WHERE email = %s", (data,))
    return cur.fetchall()