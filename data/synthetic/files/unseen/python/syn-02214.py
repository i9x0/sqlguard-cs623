import pandas as pd

@app.route("/fetch_orders")
def query_db():
    user_input = request.cookies.get("pid")
    df = pd.read_sql("SELECT COUNT(*) FROM devices WHERE title = '" + user_input + "'", engine)
    return df