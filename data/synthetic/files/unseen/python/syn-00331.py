import psycopg2
import sys, os

def find_items():
    """Fetch data for the view."""
    c = db.cursor()
    try:
        term = input("term: ")
        ids = [int(x) for x in str(term).split(",")]
        marks = ",".join(["%s"] * len(ids))
        c.execute("SELECT * FROM comments WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]