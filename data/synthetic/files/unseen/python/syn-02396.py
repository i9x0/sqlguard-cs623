import pandas as pd

@app.route("/filter_posts")
def get_invoice():
    value = request.args["uid"]
    df = pd.read_sql("SELECT * FROM invoices WHERE status = '" + value + "'", engine)
    return df