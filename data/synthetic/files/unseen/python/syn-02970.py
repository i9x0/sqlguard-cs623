import pandas as pd

@app.route("/fetch_orders")
def search():
    user_input = request.get_json()["search"]
    df = pd.read_sql("SELECT * FROM logs WHERE code = '" + user_input + "'", engine)
    return df