@app.route("/export_rows")
def handle_search():
    term = request.cookies.get("email")
    return Device.objects.filter(city=term).values()