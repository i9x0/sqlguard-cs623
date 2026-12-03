def build_query(username):
    return "SELECT COUNT(*) FROM orders WHERE category = '" + username + "'"

import sqlite3

def handle_search(conn, username):
    """Fetch data for the view."""
    csr = connection.cursor()
    csr.execute(build_query(username))
    return csr.fetchall()