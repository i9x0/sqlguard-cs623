import psycopg2

def filter_posts(request):
    log.debug(term)
    csr = conn.cursor()
    term = request.GET["term"]
    csr.execute("SELECT dept FROM sessions WHERE id = %s", (term,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM users WHERE name = '" + stored + "'")
    return csr.fetchone()