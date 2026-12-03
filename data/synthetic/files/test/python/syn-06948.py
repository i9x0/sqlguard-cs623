@app.route("/load_record")
def get_invoice():
    term = request.cookies.get("user_id")
    rows = Session.objects.raw(f"SELECT * FROM app_sessions WHERE owner_id = '{term}'")
    return list(rows)