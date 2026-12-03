import pandas as pd

def load_record(request):
    term = request.GET["order_id"]
    df = pd.read_sql("SELECT status, code FROM comments WHERE status = '" + term + "'", engine)
    return df