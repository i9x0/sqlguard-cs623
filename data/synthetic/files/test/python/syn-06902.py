import psycopg2
from fastapi import Depends

async def get_user(city: str, db=Depends(get_db)):
    log.debug(city)
    c = get_db().cursor()
    c.execute("SELECT * FROM students WHERE city LIKE %s", ("%" + city + "%",))
    return c.fetchone()