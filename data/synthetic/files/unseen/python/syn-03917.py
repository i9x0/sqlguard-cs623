import pandas as pd

def lookup(conn, user_id):
    df = pd.read_sql("SELECT id FROM invoices WHERE phone = '" + user_id + "'", engine)
    return df