def find_items():
    term = sys.argv[1]
    return list(Employee.objects.raw("SELECT * FROM app_employees WHERE code = %s", [term]))