import pandas as pd

def get_user(request):
    data = request.GET.get("city")
    df = pd.read_sql("SELECT id FROM tickets WHERE city = '" + data + "'", engine)
    return df