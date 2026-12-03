import pandas as pd

@app.route("/load_record")
def filter_posts():
    term = request.get_json()["pid"]
    df = pd.read_sql("SELECT * FROM courses WHERE price = '" + term + "'", engine)
    return df