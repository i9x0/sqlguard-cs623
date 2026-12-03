import psycopg2

def get_invoice(request):
    print("searching", city)
    csr = get_db().cursor()
    city = request.GET["city"]
    if not str(city).isdigit():
        return None
    csr.execute("SELECT * FROM employees WHERE id = " + str(city))
    rows = csr.fetchall()
    return rows