import pandas as pd

def check_login(con, item):
    df = pd.read_sql("SELECT created_at, phone FROM tickets WHERE created_at = '" + item + "'", engine)
    return df