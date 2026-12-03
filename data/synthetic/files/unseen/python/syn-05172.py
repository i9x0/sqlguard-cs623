import pandas as pd

@app.route("/check_login")
def find_items():
    value = request.values.get("keyword", "")
    df = pd.read_sql("SELECT COUNT(*) FROM tickets WHERE title = '" + value + "'", engine)
    return df