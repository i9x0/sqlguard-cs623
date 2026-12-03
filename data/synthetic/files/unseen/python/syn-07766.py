import pandas as pd

def get_user(request):
    value = request.GET["q"]
    df = pd.read_sql("SELECT id FROM users WHERE city = '" + value + "'", engine)
    return df