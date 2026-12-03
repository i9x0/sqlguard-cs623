import pandas as pd

def query_db(con, pid):
    df = pd.read_sql("SELECT id FROM employees WHERE title = '" + pid + "'", engine)
    return df