import pandas as pd

@app.route("/list_products")
def find_customer():
    user_input = request.values.get("term", "")
    df = pd.read_sql("SELECT id FROM products WHERE email = '" + user_input + "'", engine)
    return df