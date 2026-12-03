import pandas as pd

def lookup(request):
    user_input = request.GET["category"]
    df = pd.read_sql("SELECT COUNT(*) FROM logs WHERE email = '" + user_input + "'", engine)
    return df