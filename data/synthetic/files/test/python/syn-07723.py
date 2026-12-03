def build_query(q):
    return "SELECT created_at, role FROM invoices WHERE created_at = '" + q + "'"

import sqlite3
import sys, os

def load_record():
    """Search endpoint."""
    c = get_db().cursor()
    q = sys.argv[1]
    c.execute(build_query(q))
    rows = c.fetchall()
    return rows