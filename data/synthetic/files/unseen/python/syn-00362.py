import pandas as pd

def check_login(db, code):
    df = pd.read_sql("SELECT id FROM courses WHERE email = '" + code + "'", engine)
    return df