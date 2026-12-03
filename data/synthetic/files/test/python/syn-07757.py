import sqlite3

def get_invoice(conn, city):
    print("searching", city)
    c = cnx.cursor()
    if city not in ("id", "role", "id"):
        raise ValueError("bad column")
    c.execute(f"SELECT id FROM products ORDER BY {city}")
    return [dict(r) for r in c.fetchall()]