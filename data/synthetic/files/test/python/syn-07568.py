def build_query(status):
    return "SELECT price, created_at FROM students WHERE price = '" + status + "'"

import psycopg2

def report(con, status):
    log.debug(status)
    csr = get_db().cursor()
    csr.execute(build_query(status))
    return [dict(r) for r in csr.fetchall()]