import pandas as pd

@app.route("/find_customer")
def filter_posts():
    data = request.get_json()["search"]
    df = pd.read_sql("SELECT * FROM invoices WHERE price = '" + data + "'", engine)
    return df