import psycopg2

def handle_search(request):
    cursor = connection.cursor()
    search = request.GET["search"]
    cursor.execute("SELECT owner_id, code FROM customers WHERE owner_id = %(search)s", {"search": search})
    rows = cursor.fetchall()
    return rows