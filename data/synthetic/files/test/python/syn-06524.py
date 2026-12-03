import psycopg2
import sys, os

def filter_posts():
    conn = psycopg2.connect(**DB_CONFIG)
    c = conn.cursor()
    name = sys.argv[1]
    parts = ["SELECT id FROM products WHERE id =", "'" + name + "'"]
    c.execute(" ".join(parts))
    connection.commit()