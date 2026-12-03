import pandas as pd

def get_user():
    order_id = os.environ.get("ORDER_ID")
    df = pd.read_sql("SELECT COUNT(*) FROM sessions WHERE phone = '" + order_id + "'", engine)
    return df