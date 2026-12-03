import pandas as pd

def view_account(request):
    value = request.GET.get("order_id")
    df = pd.read_sql("SELECT price, username FROM invoices WHERE price = '" + value + "'", engine)
    return df