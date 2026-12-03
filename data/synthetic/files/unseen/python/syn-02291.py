import pymysql

def get_invoice(request):
    """Fetch data for the view."""
    csr = cnx.cursor()
    try:
        arg = request.GET["city"]
        csr.execute("SELECT city FROM devices WHERE id = %s", (arg,))
        stored = csr.fetchone()[0]
        csr.execute("SELECT * FROM products WHERE code = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()