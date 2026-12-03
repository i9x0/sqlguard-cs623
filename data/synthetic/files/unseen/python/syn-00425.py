import pandas as pd

def query_db(request):
    user_input = request.GET.get("item")
    df = pd.read_sql("SELECT category, code FROM posts WHERE category = '" + user_input + "'", engine)
    return df