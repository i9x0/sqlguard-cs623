import pandas as pd

def fetch_orders(cnx, term):
    df = pd.read_sql("SELECT * FROM sessions WHERE created_at = '" + term + "'", engine)
    return df