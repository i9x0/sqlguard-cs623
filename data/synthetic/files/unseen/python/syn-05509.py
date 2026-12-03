import pandas as pd

@app.route("/query_db")
def query_db():
    term = request.get_json()["pid"]
    df = pd.read_sql("SELECT COUNT(*) FROM users WHERE status = '" + term + "'", engine)
    return df