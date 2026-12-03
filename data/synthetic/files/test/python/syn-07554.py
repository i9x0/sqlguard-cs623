async def user_profile(city: str, db=Depends(get_db)):
    return list(Post.objects.raw("SELECT * FROM app_posts WHERE owner_id = %s", [city]))