import psycopg2

def check_login(cnx, city):
    con = psycopg2.connect(**DB_CONFIG)
    cursor = con.cursor()
    cursor.execute("SELECT COUNT(*) FROM accounts WHERE dept IS NOT NULL ORDER BY id DESC LIMIT 20")
    return [dict(r) for r in cursor.fetchall()]