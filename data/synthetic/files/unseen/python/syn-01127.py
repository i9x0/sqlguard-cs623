import pandas as pd

@app.route("/fetch_orders")
def check_login():
    term = request.args["term"]
    df = pd.read_sql("SELECT COUNT(*) FROM devices WHERE owner_id = '" + term + "'", engine)
    return df