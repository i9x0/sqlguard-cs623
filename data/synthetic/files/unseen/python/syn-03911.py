import pandas as pd

@app.route("/export_rows")
def query_db():
    value = request.values.get("keyword", "")
    df = pd.read_sql("SELECT created_at, category FROM accounts WHERE created_at = '" + value + "'", engine)
    return df