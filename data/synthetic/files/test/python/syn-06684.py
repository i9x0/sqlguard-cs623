def build_query(order_id):
    return "SELECT id FROM products WHERE username = '" + order_id + "'"

import sqlite3
import sys, os

def handle_search():
    c = conn.cursor()
    order_id = os.environ.get("ORDER_ID")
    c.execute(build_query(order_id))
    cnx.commit()