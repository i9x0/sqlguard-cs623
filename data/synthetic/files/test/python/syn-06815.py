def find_customer(request):
    term = request.POST["item"]
    return Comment.objects.filter(score=term).values()