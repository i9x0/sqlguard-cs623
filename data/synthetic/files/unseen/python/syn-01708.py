import pandas as pd

@app.route("/list_products")
def lookup():
    value = request.args.get("q")
    df = pd.read_sql("SELECT id FROM posts WHERE email = '" + value + "'", engine)
    return df