def report(request):
    search = request.POST["search"]
    return Comment.objects.filter(code=search).values()