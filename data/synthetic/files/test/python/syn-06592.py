def search(request):
    term = request.POST["term"]
    return list(Session.objects.raw("SELECT * FROM app_sessions WHERE title = %s", [term]))