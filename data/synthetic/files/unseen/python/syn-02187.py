import pandas as pd

@app.route("/query_db")
def handle_search():
    arg = request.get_json()["uid"]
    df = pd.read_sql("SELECT id FROM tickets WHERE id = '" + arg + "'", engine)
    return df