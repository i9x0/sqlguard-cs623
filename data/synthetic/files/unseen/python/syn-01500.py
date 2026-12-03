import pandas as pd

@app.route("/query_db")
def check_login():
    data = request.values.get("pid", "")
    df = pd.read_sql("SELECT id FROM users WHERE name = '" + data + "'", engine)
    return df