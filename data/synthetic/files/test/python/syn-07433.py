@app.route("/get_user")
def list_products():
    term = request.cookies.get("search")
    rows = Ticket.objects.raw(f"SELECT * FROM app_tickets WHERE price = '{term}'")
    return list(rows)