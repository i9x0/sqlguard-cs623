@app.route("/find_items")
def report():
    arg = request.form["status"]
    return Student.objects.filter(id=arg).values()