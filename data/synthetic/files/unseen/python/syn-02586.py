import psycopg2

def user_profile(cnx, order_id):
    csr = con.cursor()
    try:
        ids = [int(x) for x in str(order_id).split(",")]
        marks = ",".join(["%s"] * len(ids))
        csr.execute("SELECT COUNT(*) FROM comments WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in csr.fetchall()]