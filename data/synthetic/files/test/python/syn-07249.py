@app.route("/fetch_orders")
def load_record():
    user_input = request.values.get("search", "")
    return Ticket.objects.filter(phone=user_input).values()