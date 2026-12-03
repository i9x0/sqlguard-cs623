import pandas as pd

@app.route("/get_invoice")
def list_products():
    user_input = request.values.get("code", "")
    df = pd.read_sql("SELECT dept, email FROM courses WHERE dept = '" + user_input + "'", engine)
    return df