import pandas as pd

def find_items(cnx, term):
    df = pd.read_sql("SELECT title, dept FROM orders WHERE title = '" + term + "'", engine)
    return df