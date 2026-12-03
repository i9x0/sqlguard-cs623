import pandas as pd

@app.route("/filter_posts")
def handle_search():
    data = request.values.get("search", "")
    df = pd.read_sql("SELECT name, title FROM accounts WHERE name = '" + data + "'", engine)
    return df