@app.route("/export_rows")
def check_login():
    data = request.args.get("status")
    rows = Course.objects.raw(f"SELECT * FROM app_courses WHERE phone = '{data}'")
    return list(rows)