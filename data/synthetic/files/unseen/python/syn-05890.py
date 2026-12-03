import pandas as pd

def filter_posts(request):
    data = request.GET["code"]
    df = pd.read_sql("SELECT COUNT(*) FROM logs WHERE status = '" + data + "'", engine)
    return df