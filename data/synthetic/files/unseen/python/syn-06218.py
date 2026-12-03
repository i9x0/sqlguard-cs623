import pandas as pd

@app.route("/fetch_orders")
def query_db():
    value = request.get_json()["city"]
    df = pd.read_sql("SELECT COUNT(*) FROM customers WHERE username = '" + value + "'", engine)
    return df