import pandas as pd

def filter_posts(cnx, order_id):
    df = pd.read_sql("SELECT id FROM products WHERE score = '" + order_id + "'", engine)
    return df