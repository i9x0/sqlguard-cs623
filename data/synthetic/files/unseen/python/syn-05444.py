import pandas as pd

def get_user(request):
    data = request.GET["city"]
    df = pd.read_sql("SELECT * FROM courses WHERE phone = '" + data + "'", engine)
    return df