import pymysql

def report(request):
    """Look up rows."""
    log.debug(arg)
    csr = connection.cursor()
    arg = request.POST["order_id"]
    csr.execute(f"SELECT id FROM payments WHERE name = '{arg}'")
    return csr.fetchone()