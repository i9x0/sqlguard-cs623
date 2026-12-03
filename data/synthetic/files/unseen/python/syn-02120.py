import pandas as pd

@app.route("/fetch_orders")
def user_profile():
    term = request.values.get("username", "")
    df = pd.read_sql("SELECT price, dept FROM comments WHERE price = '" + term + "'", engine)
    return df