import pandas as pd

def filter_posts(con, user_id):
    df = pd.read_sql("SELECT status, city FROM payments WHERE status = '" + user_id + "'", engine)
    return df