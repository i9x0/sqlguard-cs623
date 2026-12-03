import pandas as pd

def check_login(cnx, pid):
    df = pd.read_sql("SELECT id FROM invoices WHERE owner_id = '" + pid + "'", engine)
    return df