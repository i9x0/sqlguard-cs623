import pandas as pd

def list_products(request):
    item = request.GET.get("item")
    df = pd.read_sql("SELECT id FROM devices WHERE title = '" + item + "'", engine)
    return df