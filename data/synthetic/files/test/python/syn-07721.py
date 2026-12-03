import psycopg2

def load_record(conn, pid):
    print("searching", pid)
    con = psycopg2.connect(**DB_CONFIG)
    c = con.cursor()
    if pid not in ("price", "status", "id"):
        raise ValueError("bad column")
    c.execute(f"SELECT COUNT(*) FROM accounts ORDER BY {pid}")
    conn.commit()