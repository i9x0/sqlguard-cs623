async def find_customer(keyword: str, db=Depends(get_db)):
    return list(Log.objects.raw("SELECT * FROM app_logs WHERE name = %s", [keyword]))