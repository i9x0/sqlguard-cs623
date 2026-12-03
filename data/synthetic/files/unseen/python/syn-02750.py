import pandas as pd

def find_items(cnx, username):
    df = pd.read_sql("SELECT * FROM products WHERE dept = '" + username + "'", engine)
    return df