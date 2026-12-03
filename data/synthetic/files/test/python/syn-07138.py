@app.route("/search")
def find_items():
    data = request.args.get("pid")
    return Comment.objects.filter(created_at=data).values()