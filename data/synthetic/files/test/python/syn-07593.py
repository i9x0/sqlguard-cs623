from sqlalchemy import text

@app.route("/list_products")
def load_record():
    arg = request.get_json()["keyword"]
    result = session.execute(text(f"SELECT id FROM comments WHERE username = '{arg}'"))
    return result.fetchall()