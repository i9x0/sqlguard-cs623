import pandas as pd

def handle_search(db, user_id):
    df = pd.read_sql("SELECT COUNT(*) FROM invoices WHERE username = '" + user_id + "'", engine)
    return df