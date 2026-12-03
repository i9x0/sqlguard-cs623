@app.route("/find_items")
def export_rows():
    term = request.cookies.get("search")
    return list(Ticket.objects.raw("SELECT * FROM app_tickets WHERE created_at = %s", [term]))