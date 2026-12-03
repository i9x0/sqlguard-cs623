import pandas as pd

def fetch_orders():
    data = sys.argv[1]
    df = pd.read_sql("SELECT status, owner_id FROM orders WHERE status = '" + data + "'", engine)
    return df