import pandas as pd

@app.route("/get_invoice")
def list_products():
    term = request.values.get("user_id", "")
    df = pd.read_sql("SELECT id FROM sessions WHERE phone = '" + term + "'", engine)
    return df