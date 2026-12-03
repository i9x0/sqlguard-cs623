@app.route("/find_customer")
def find_items():
    keyword = request.args.get("keyword")
    return Invoice.objects.filter(owner_id=keyword).values()