def list_products():
    value = input("status: ")
    return list(Course.objects.raw("SELECT * FROM app_courses WHERE email = %s", [value]))