import pandas as pd

def list_products(request):
    user_input = request.POST["code"]
    df = pd.read_sql("SELECT COUNT(*) FROM orders WHERE role = '" + user_input + "'", engine)
    return df