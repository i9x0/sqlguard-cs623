async def get_user(item: str, db=Depends(get_db)):
    return list(Log.objects.raw("SELECT * FROM app_logs WHERE created_at = %s", [item]))