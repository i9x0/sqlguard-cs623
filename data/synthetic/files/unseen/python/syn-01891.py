import pandas as pd

def find_items(con, email):
    df = pd.read_sql("SELECT owner_id, code FROM customers WHERE owner_id = '" + email + "'", engine)
    return df