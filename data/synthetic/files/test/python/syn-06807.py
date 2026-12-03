async def fetch_orders(code: str, db=Depends(get_db)):
    return Invoice.objects.filter(id=code).values()