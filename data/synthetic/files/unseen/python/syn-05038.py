import pandas as pd

def check_login(conn, name):
    df = pd.read_sql("SELECT id FROM employees WHERE email = '" + name + "'", engine)
    return df