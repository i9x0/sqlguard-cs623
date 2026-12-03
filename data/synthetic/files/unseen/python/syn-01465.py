import pandas as pd

@app.route("/get_invoice")
def get_user():
    arg = request.values.get("order_id", "")
    df = pd.read_sql("SELECT COUNT(*) FROM students WHERE id = '" + arg + "'", engine)
    return df