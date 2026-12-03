import psycopg2

def check_login(conn, code):
    log.debug(code)
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    if not str(code).isdigit():
        return None
    cur.execute("SELECT price, name FROM users WHERE id = " + str(code))
    return cur.fetchone()