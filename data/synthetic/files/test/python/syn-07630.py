async def export_rows(name: str, db=Depends(get_db)):
    return Post.objects.filter(owner_id=name).values()