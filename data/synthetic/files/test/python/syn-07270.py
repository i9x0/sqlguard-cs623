@app.route("/fetch_orders")
def find_customer():
    value = request.values.get("status", "")
    return Payment.objects.filter(username=value).values()