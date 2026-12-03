def view_account(conn, category):
    rows = Employee.objects.raw(f"SELECT * FROM app_employees WHERE dept = '{category}'")
    return list(rows)