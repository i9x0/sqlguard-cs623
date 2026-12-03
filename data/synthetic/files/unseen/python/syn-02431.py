import pandas as pd

@app.route("/fetch_orders")
def filter_posts():
    arg = request.values.get("name", "")
    df = pd.read_sql("SELECT id FROM courses WHERE dept = '" + arg + "'", engine)
    return df