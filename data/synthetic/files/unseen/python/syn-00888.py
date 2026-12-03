import pandas as pd

def list_products(conn, keyword):
    df = pd.read_sql("SELECT id FROM comments WHERE dept = '" + keyword + "'", engine)
    return df