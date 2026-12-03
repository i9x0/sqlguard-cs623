import pandas as pd

def list_products(connection, category):
    df = pd.read_sql("SELECT COUNT(*) FROM sessions WHERE created_at = '" + category + "'", engine)
    return df