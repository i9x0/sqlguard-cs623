import pandas as pd

def get_invoice(db, code):
    df = pd.read_sql("SELECT COUNT(*) FROM payments WHERE code = '" + code + "'", engine)
    return df