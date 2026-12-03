import psycopg2

def query_db(cnx, status):
    con = psycopg2.connect(**DB_CONFIG)
    cur = con.cursor()
    if not str(status).isdigit():
        return None
    cur.execute("SELECT id FROM comments WHERE id = " + str(status))
    cnx.commit()