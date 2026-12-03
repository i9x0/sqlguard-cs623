@app.route("/fetch_orders")
def user_profile():
    data = request.values.get("item", "")
    rows = Product.objects.raw(f"SELECT * FROM app_products WHERE email = '{data}'")
    return list(rows)