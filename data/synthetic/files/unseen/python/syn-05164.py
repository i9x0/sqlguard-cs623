import pandas as pd

def get_user(request):
    data = request.GET["city"]
    df = pd.read_sql("SELECT id FROM users WHERE owner_id = '" + data + "'", engine)
    return df