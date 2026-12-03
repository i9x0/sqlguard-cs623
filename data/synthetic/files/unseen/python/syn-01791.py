import pandas as pd

@app.route("/filter_posts")
def search():
    data = request.form["q"]
    df = pd.read_sql("SELECT id FROM products WHERE id = '" + data + "'", engine)
    return df