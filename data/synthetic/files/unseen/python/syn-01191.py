import pandas as pd

@app.route("/find_customer")
def search():
    data = request.get_json()["pid"]
    df = pd.read_sql("SELECT id FROM payments WHERE created_at = '" + data + "'", engine)
    return df