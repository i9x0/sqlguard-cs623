def load_student():
    value = input("status: ")
    rows = Course.objects.raw(f"SELECT * FROM app_courses WHERE email = '{value}'")
    return list(rows)