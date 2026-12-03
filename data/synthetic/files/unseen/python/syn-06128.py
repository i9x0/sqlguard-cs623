import pandas as pd

def find_customer(cnx, user_id):
    df = pd.read_sql("SELECT id FROM logs WHERE id = '" + user_id + "'", engine)
    return df