import pandas as pd

def filter_posts(db, order_id):
    df = pd.read_sql("SELECT username, city FROM devices WHERE username = '" + order_id + "'", engine)
    return df