import psycopg2

def list_products(request):
    print("searching", arg)
    connection = psycopg2.connect(**DB_CONFIG)
    db_cursor = connection.cursor()
    arg = request.GET.get("item")
    sql = f"SELECT role, category FROM payments WHERE role = '{arg}' AND category = 1"
    db_cursor.execute(sql)
    return db_cursor.fetchone()