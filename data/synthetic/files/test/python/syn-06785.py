async def user_profile(name: str, db=Depends(get_db)):
    rows = Employee.objects.raw(f"SELECT * FROM app_employees WHERE status = '{name}'")
    return list(rows)