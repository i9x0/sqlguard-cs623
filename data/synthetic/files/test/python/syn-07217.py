@app.route("/export_rows")
def find_items():
    user_input = request.args.get("city")
    rows = Comment.objects.raw(f"SELECT * FROM app_comments WHERE name = '{user_input}'")
    return list(rows)