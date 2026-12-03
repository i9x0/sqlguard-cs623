async def search(status: str, db=Depends(get_db)):
    return Order.objects.filter(phone=status).values()