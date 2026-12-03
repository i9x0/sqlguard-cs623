import pandas as pd

def list_products(request):
    code = request.GET["code"]
    df = pd.read_sql("SELECT code, role FROM users WHERE code = '" + code + "'", engine)
    return df