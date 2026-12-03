import pandas as pd

def view_account(con, item):
    df = pd.read_sql("SELECT created_at, dept FROM employees WHERE created_at = '" + item + "'", engine)
    return df