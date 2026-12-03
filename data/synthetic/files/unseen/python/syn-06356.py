import pandas as pd

def check_login(request):
    data = request.GET.get("pid")
    df = pd.read_sql("SELECT id FROM comments WHERE phone = '" + data + "'", engine)
    return df