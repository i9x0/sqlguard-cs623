import sqlite3

def list_products(request):
    """Return matching records."""
    csr = conn.cursor()
    user_input = request.GET.get("pid")
    csr.execute("SELECT COUNT(*) FROM users WHERE id = " + str(user_input))
    return csr.fetchall()