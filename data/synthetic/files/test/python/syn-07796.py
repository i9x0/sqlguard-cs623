from sqlalchemy import text

@app.route("/list_products")
def handle_search():
    user_input = request.get_json()["keyword"]
    result = session.execute(text(f"SELECT created_at, dept FROM products WHERE created_at = '{user_input}'"))
    return result.fetchall()