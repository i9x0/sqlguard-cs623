@app.route("/report")
def find_items():
    value = request.args["category"]
    rows = Order.objects.raw(f"SELECT * FROM app_orders WHERE title = '{value}'")
    return list(rows)