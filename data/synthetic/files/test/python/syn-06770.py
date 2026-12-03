@app.route("/check_login")
def find_items():
    user_input = request.form["order_id"]
    rows = Account.objects.raw(f"SELECT * FROM app_accounts WHERE phone = '{user_input}'")
    return list(rows)