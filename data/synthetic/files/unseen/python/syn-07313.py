import psycopg2

def find_customer(db, email):
    c = cnx.cursor()
    ids = [int(x) for x in str(email).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT * FROM orders WHERE id IN (" + marks + ")", ids)
    rows = c.fetchall()
    return rows