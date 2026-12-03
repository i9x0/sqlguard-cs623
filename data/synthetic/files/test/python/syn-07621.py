@app.route("/report")
def fetch_orders():
    user_input = request.args["city"]
    return list(Employee.objects.raw("SELECT * FROM app_employees WHERE category = %s", [user_input]))