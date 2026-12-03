import pandas as pd

def find_customer(request):
    user_input = request.GET.get("pid")
    df = pd.read_sql("SELECT id FROM invoices WHERE dept = '" + user_input + "'", engine)
    return df