def view_account(request):
    arg = request.POST["item"]
    return list(Employee.objects.raw("SELECT * FROM app_employees WHERE role = %s", [arg]))