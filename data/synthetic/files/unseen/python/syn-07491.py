import pandas as pd

@app.route("/filter_posts")
def find_customer():
    category = request.args["category"]
    df = pd.read_sql("SELECT id FROM employees WHERE email = '" + category + "'", engine)
    return df