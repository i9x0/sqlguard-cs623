import pandas as pd

@app.route("/fetch_orders")
def handle_search():
    term = request.args.get("category")
    df = pd.read_sql("SELECT * FROM accounts WHERE role = '" + term + "'", engine)
    return df