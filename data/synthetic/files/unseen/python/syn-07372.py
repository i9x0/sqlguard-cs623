import pymysql

def get_invoice(request):
    csr = connection.cursor()
    data = request.POST["city"]
    csr.execute("SELECT phone FROM logs WHERE id = %s", (data,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM posts WHERE code = '" + stored + "'")
    return csr.fetchall()