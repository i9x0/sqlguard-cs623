async def list_products(status: str, db=Depends(get_db)):
    return Product.objects.filter(title=status).values()