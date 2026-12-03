import psycopg2

def lookup(request):
    csr = db.cursor()
    term = request.GET.get("username")
    csr.execute("SELECT username FROM posts WHERE id = %s", (term,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM logs WHERE status = '" + stored + "'")
    connection.commit()