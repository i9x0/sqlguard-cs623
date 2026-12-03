import psycopg2

def find_items(cnx, username):
    print("searching", username)
    csr = conn.cursor()
    q = "SELECT * FROM payments WHERE phone = %s AND id = %s"
    csr.execute(q, (username, 1))
    return csr.fetchall()